import asyncio

import aiohttp
from aiohttp import BasicAuth, ServerConnectionError

from bot.misc.VPN.BaseVpn import BaseVpn


class WireGuard(BaseVpn):
    """
    Класс для взаимодействия с API WG
    https://github.com/ARLIKIN/WgApi
    """
    NAME_VPN = 'WireGuard 🐉'
    API_URL: str
    ADMIN_USERNAME: str
    ADMIN_PASSWORD: str
    AUTH: BasicAuth

    def __init__(self, server):
        self.API_URL = server.ip
        self.ADMIN_USERNAME = server.login
        self.ADMIN_PASSWORD = server.password

    async def login(self):
        self.AUTH = BasicAuth(self.ADMIN_USERNAME, self.ADMIN_PASSWORD)

    async def get_all_user_server(self):
        """
        Метод получение всех имен пользователей.
        :return: dict{success: True, users: [wg0-client-name_key,]}
        """
        async with aiohttp.ClientSession(auth=self.AUTH) as session:
            async with session.get(f'{self.API_URL}/users') as response:
                if response.status == 200:
                    return await response.json()
                else:
                    error_msg = await response.text()
                    raise ServerConnectionError(f'Error: {response.status} - {error_msg}')

    async def get_client(self, name):
        """
        Метод получения ключа от WG.
        :param name:
        :return: dict{config:str, success: True}
        """
        payload = {'name_key': name}
        async with aiohttp.ClientSession(auth=self.AUTH) as session:
            async with session.get(
                    f'{self.API_URL}/getConfig',
                    json=payload
            ) as response:
                if response.status == 200:
                    return await response.json()
                elif response.status == 404:
                    return None
                else:
                    error_msg = await response.text()
                    return f'Error: {response.status} - {error_msg}'

    async def add_client(self, name, limit_ip, limit_gb):
        """
         Метод создание ключа WG.
        :param name: Имя ключа
        :param limit_ip: Не используется
        :param limit_gb: Не используется
        :return: dict{config: str, success: True}
        """
        payload = {'name_key': name}
        async with aiohttp.ClientSession(auth=self.AUTH) as session:
            async with session.post(
                    f'{self.API_URL}/createWG',
                    json=payload
            ) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    error_msg = await response.text()
                    raise f'Error: {response.status} - {error_msg}'

    async def delete_client(self, telegram_id):
        """
        Метод удаление ключа WG с сервера.
        :param telegram_id: название ключа
        :return: dict{success: True}
        """
        payload = {'name_key': telegram_id}
        async with aiohttp.ClientSession(auth=self.AUTH) as session:
            async with session.delete(
                    f'{self.API_URL}/deleteWG',
                    json=payload
            ) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    error_msg = await response.text()
                    raise f'Error: {response.status} - {error_msg}'

    async def get_key_user(self, name, name_key):
        """
        Метод модификации ключа от WG
        :param name: имя ключа
        :param name_key: название ключа которое будет приписано к ответу
        :return: dict{config:str, name_key:str}
        """
        client =  await self.get_client(name)
        if client is None:
            key = await self.add_client(name, 0, 0)
            return await self.update_key_name(key.get('config'), name_key)
        return await self.update_key_name(client.get('config'), name_key)

    async def update_key_name(self, key, name_key):
        try:
            return dict(config=key, name_key=name_key)
        except Exception as e:
            print(e)
        return key


async def main():
    class Test:
        ip: str
        login: str
        password: str
    test = Test()
    test.ip = 'http://193.100.10.10:8080'
    test.login = 'admin'
    test.password = '123'
    wg = WireGuard(test)
    await wg.login()
    print(await wg.add_client('test', 0, 0))
    print(await wg.get_client('test6'))
    print(await wg.get_all_user_server())
    print(await wg.get_key_user('test', 'user'))
    print(await wg.delete_client('test'))

if __name__ == '__main__':
    asyncio.run(main())

