import logging

from aiogram.enums import ParseMode
from aiogram.types import FSInputFile, Message
from aiogram.utils.formatting import Text
from sqlalchemy.ext.asyncio import AsyncSession

from bot.database.methods.get import (
    get_person,
    get_free_server_id,
    get_key_id,
    get_name_location_server
)
from bot.database.methods.insert import add_payment, add_donate, add_key
from bot.database.methods.update import (
    add_referral_balance_person,
    add_time_key,
    update_switch_key,
    server_space_update,
    update_server_key,
)
from bot.handlers.user.keys_user import get_img_type_vpn
from bot.keyboards.inline.user_inline import (
    choose_type_vpn,
    pay_and_check,
    user_menu, instruction_manual
)
from bot.misc.VPN.ServerManager import ServerManager
from bot.misc.language import Localization, get_lang
from bot.misc.util import CONFIG
from bot.service.edit_message import edit_message, choosing_protocol_or_server

log = logging.getLogger(__name__)

_ = Localization.text


class PaymentSystem:
    TOKEN: str
    CHECK_PERIOD = 50 * 60
    STEP = 5
    TIME_DELETE: int = 5 * 60
    TYPE_PAYMENT: str
    KEY_ID: int
    MESSAGE_ID_PAYMENT: Message = None
    session: AsyncSession = None


    def  __init__(
            self,
            session,
            message,
            user_id,
            donate,
            key_id,
            id_prot,
            id_loc,
            price=None,
            month_count=None
    ):
        self.session = session
        self.message: Message = message
        self.user_id = user_id
        self.price = price
        self.month_count = month_count
        self.TYPE_PAYMENT = donate
        self.KEY_ID = key_id
        self.ID_PROT = id_prot
        self.ID_LOC = id_loc
        log.info(f'payment system: {self.TYPE_PAYMENT}')

    async def to_pay(self):
        raise NotImplementedError()

    async def pay_button(self, link_pay, delete=True, webapp=False):

        lang_user = await get_lang(self.session, self.user_id)
        if delete:
            try:
                await self.message.delete()
            except Exception:
                log.info('error delete message')
        self.MESSAGE_ID_PAYMENT = await self.message.answer_photo(
            FSInputFile('bot/img/pay_subscribe.jpg'),
            _('payment_balance_text', lang_user).format(price=self.price),
            reply_markup=await pay_and_check(link_pay, lang_user, webapp)
        )


    async def delete_pay_button(self, name_payment):
        if self.MESSAGE_ID_PAYMENT is not None:
            try:
                await self.message.bot.delete_message(
                    self.user_id,
                    self.MESSAGE_ID_PAYMENT.message_id
                )
                log.info(
                    f'user ID: {self.user_id}'
                    f' delete payment {self.price} RUB '
                    f'Payment - {name_payment}'
                )
            except Exception as e:
                log.error(
                    f'error delete pay button {e} payment {name_payment}'
                )
            finally:
                self.MESSAGE_ID_PAYMENT = None

    async def successful_payment(
        self, total_amount, name_payment, id_payment=None
    ):
        log.info(
            f'user ID: {self.user_id}'
            f' success payment {total_amount} RUB '
            f'Payment - {name_payment} '
            f'Type payment {self.TYPE_PAYMENT}'
        )
        lang_user = await get_lang(self.session, self.user_id)
        await add_payment(
            self.session,
            self.user_id,
            total_amount,
            name_payment,
            id_payment=id_payment,
            month_count=self.month_count
        )
        if self.TYPE_PAYMENT == CONFIG.type_payment.get(0):
            person = await get_person(self.session, self.user_id)
            await self.message.answer(
                _('payment_success', lang_user)
                .format(total_month=self.month_count)
            )

            server = await get_free_server_id(
                self.session,
                self.ID_LOC,
                self.ID_PROT
            )
            if server is None:
                await add_key(
                    self.session,
                    person.tgid,
                    self.month_count * CONFIG.COUNT_SECOND_MOTH,
                    id_payment=id_payment,
                )
                await self.send_admin_new_pay(person)
                return
            key = await add_key(
                self.session,
                person.tgid,
                self.month_count * CONFIG.COUNT_SECOND_MOTH,
                id_payment=id_payment,
                server_id=server.id
            )
            try:
                download = await self.message.answer(
                    _('download', lang_user)
                )
                key = await get_key_id(self.session, key.id)
                server_manager = ServerManager(key.server_table)
                await server_manager.login()
                if await server_manager.add_client(
                        self.user_id, key.id
                ) is None:
                    raise Exception('user/main.py add client error')
                name_location = await get_name_location_server(
                    self.session,
                    key.server_table.id
                )
                config = await server_manager.get_key(
                    self.user_id,
                    name_key=name_location,
                    key_id=key.id
                )
                server_parameters = await server_manager.get_all_user()

                await server_space_update(
                    self.session,
                    server.id,
                    len(server_parameters)
                )
            except Exception as e:
                await update_server_key(self.session, key.id)
                await self.message.answer(
                    _('server_not_connected', lang_user)
                )
                log.error(e)
                log.error('error get config')
                return
            await download.delete()
            connect_message = _('how_to_connect', lang_user).format(
                name_vpn=ServerManager.VPN_TYPES.get(key.server_table.type_vpn)
                .NAME_VPN,
                config=config,
            )
            photo = await get_img_type_vpn(key)
            await edit_message(
                self.message,
                photo=photo,
                caption=connect_message,
                reply_markup=await instruction_manual(
                    lang_user,
                    key.server_table.type_vpn
                ),
                parse_mode = ParseMode.MARKDOWN
            )
            await self.send_admin_new_pay(person)
        elif self.TYPE_PAYMENT == CONFIG.type_payment.get(1):
            await add_time_key(
                self.session,
                int(self.KEY_ID),
                self.month_count * CONFIG.COUNT_SECOND_MOTH,
                id_payment=id_payment
            )
            person = await get_person(self.session, self.user_id)
            await self.message.answer(
                _('payment_success_extend', lang_user)
                .format(total_month=self.month_count)
            )
            text = Text(
                _('admin_message_payment_success', CONFIG.languages)
                .format(
                    username=person.username,
                    user_id=self.user_id,
                    month_count=self.month_count,
                    price=self.price
                )
            )
            await self.message.bot.send_message(
                CONFIG.admin_tg_id,
                **text.as_kwargs()
            )
            await self.message.answer_photo(
                photo=FSInputFile('bot/img/main_menu.jpg'),
                reply_markup=await user_menu(lang_user, person.tgid)
            )
            return
        elif self.TYPE_PAYMENT == CONFIG.type_payment.get(2):
            person = await get_person(self.session, self.user_id)
            await add_donate(self.session, person.username, self.price)
            await self.message.answer(
                _('donate_successful', lang_user)
            )
            text = Text(
                _('admin_message_payment_success_donate', CONFIG.languages)
                .format(
                    username=person.username,
                    user_id=self.user_id,
                    price=self.price
                )
            )
            await self.message.bot.send_message(
                CONFIG.admin_tg_id,
                **text.as_kwargs()
            )
            await self.message.answer_photo(
                photo=FSInputFile('bot/img/main_menu.jpg'),
                reply_markup=await user_menu(lang_user, person.tgid)
            )
            return
        elif self.TYPE_PAYMENT == CONFIG.type_payment.get(3):
            person = await get_person(self.session, self.user_id)
            await update_switch_key(self.session, self.KEY_ID, True)
            await self.message.answer(
                _('payment_success_switch', lang_user),
            )
            await choosing_protocol_or_server(
                self.message,
                self.session,
                self.user_id,
                lang_user,
                key_id=self.KEY_ID,
                back_data='back_general_menu_btn'
            )
            text = Text(
                _('admin_message_payment_success_switch', CONFIG.languages)
                .format(
                    username=person.username,
                    user_id=self.user_id,
                    price=self.price
                )
            )
            await self.message.bot.send_message(
                CONFIG.admin_tg_id,
                **text.as_kwargs()
            )
            return
        else:
            log.error(f'type payment {self.TYPE_PAYMENT} not found')
            await self.message.bot.send_message(
                self.user_id,
                _('error_send_admin', lang_user)
            )
            return
        person = await get_person(self.session, self.user_id)
        if person.referral_user_tgid is not None:
            referral_user = person.referral_user_tgid
            referral_balance = (
                int(total_amount * (CONFIG.referral_percent * 0.01))
            )
            await add_referral_balance_person(
                self.session,
                referral_balance,
                referral_user
            )
            await self.message.bot.send_message(
                referral_user,
                _(
                    'reff_add_balance',
                    await get_lang(self.session, referral_user)).format(
                    referral_balance=referral_balance
                )
            )

    async def send_admin_new_pay(self, person):
        text = Text(
            _('admin_message_payment_success', CONFIG.languages)
            .format(
                username=person.username,
                user_id=self.user_id,
                month_count=self.month_count,
                price=self.price
            )
        )
        await self.message.bot.send_message(
            CONFIG.admin_tg_id,
            **text.as_kwargs()
        )
