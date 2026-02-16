# EXTRA VPN Bot for Telegram
[ فارسی](https://github.com/mohammadham/EXTRA_VPN_BOT/blob/master/README_FA.md)
      [Russian ](https://github.com/mohammadham/EXTRA_VPN_BOT/blob/master/README_RU.md)
## **Installation and Configuration Guide** ##

## Rent a Server

### Choose a VPS server for the bot and VPN based on the following parameters:

1. **HDD Capacity**: If you plan to install not only VPN but also the bot on the server, you need a server with **20 GB HDD**
2. **Server Location**: This directly affects VPN speed—the closer the server is to the end user, the faster their internet. Good choices are **Amsterdam, Turkey, and other European countries**
3. **Server Bandwidth (Internet Speed)**: This parameter determines how many people the server can accommodate (if bandwidth is 200 Mbps, the server can fit approximately 100-120 people)
4. **Server OS must be Ubuntu 22.04**
5. **Processor and RAM** don't have a significant impact. For servers with only VPN, you can safely use the minimum settings. For a server with the bot, you need **2 GB RAM** and preferably **2 CPU cores**

**I can suggest the following options:**

https://aeza.net/en/virtual-servers - €10

https://justhost.ru/ - 800₽

## Connecting to the Server

After renting, you will be given the server IP and password

Use any program to connect via SSH, I recommend **[MobaXterm](https://mobaxterm.mobatek.net/download.html)**

If you have Linux or Mac, then use **[WindTerm](https://github.com/kingToolbox/WindTerm/releases/tag/2.6.0)**
Scroll to the very bottom and download the program for your platform

**After installing (WindTerm):**

  1. Click Session
  2. New Session
  3. Select SSH
  4. Enter the server IP address in the "Host (H)" field
  5. Click Connect at the bottom
  6. In the Authorization window, go to the Account tab
  7. Enter **root** in the User field
  8. Enter the password in the Password field

**After installing (MobaXterm):**

  1. Click Session
  2. Select SSH
  3. Enter the IP address in the Remote host field
  4. Click OK
  5. In the main menu, select your server and the connection will begin
  6. You will be asked to enter login, type **root**
  7. Enter the password (usually sent in an email along with the IP address).
     Don't be alarmed if you don't see what you're typing—it's actually being entered, just hidden as a security measure against prying eyes.

## Installing the Bot on the Server

Copy and paste these commands into the command line:

1. Update all standard packages

        sudo apt update && sudo apt upgrade -y && sudo apt install curl && apt-get install gettext

2. Install Docker

        curl -fSL https://get.docker.com -o get-docker.sh && sudo sh ./get-docker.sh && sudo apt install docker-compose-plugin

3. Transfer the VPNHubBot folder from the archive to the server
4. Navigate to the folder

       cd VPNHubBot

5. Open the `.env` file and fill in all fields:
    ````
    NAME= Your bot's name
    LANGUAGES= ru or en - The bot's default language
    ADMIN_TG_ID= Your Telegram ID, get it here -> https://t.me/userinfobot
    MONTH_COST=150,390,800,1600 - Price in rubles for 1,3,6,12 month subscriptions
    FREE_SWITCH_LOCATION=1 - Number of free key location changes
    PRICE_SWITCH_LOCATION=50 - Price in rubles for changing the key location
    TRIAL_PERIOD= Trial period, specified in seconds. If you change the default value, don't forget to update it in the trial_message text
    UTC_TIME= Timezone, Moscow time is set by default
    LIMIT_IP= Maximum number of devices on which the user can use the key (0 - unlimited)
    LIMIT_GB= Maximum GB for the user (0 - unlimited)
    TG_TOKEN= Bot token, get it from BotFather https://t.me/BotFather
    TOKEN_STARS= off - Remove "off" if you want to enable Telegram Stars
    YOOMONEY_TOKEN= YooMoney token. To get it:
            1) Register an application at https://yoomoney.ru/myservices/new,
               specify the bot in the links, DO NOT CHECK the box at the bottom!
            2) Get the token by running the script on this page:
               https://colab.research.google.com/drive/1QtFtyttF_kq67DUxLjhstE08CaUWQ_RG?usp=sharing
               You need to enter your data in the second block and run each block using the circular button on the top left.
               After that, it will display 2 links and an input field. Click the first link, and after confirmation, you'll be redirected to Telegram.
               At that moment, there will be "code=" in the address bar. Copy everything after "=" and paste it into the input field,
               press Enter, and you'll receive your token
    YOOMONEY_WALLET= YooMoney wallet number
    LAVA_TOKEN_SECRET= You can get the secret token here https://business.lava.ru/ Register a project
                       Add bot rules to the description https://telegra.ph/Pravila-11-10-41
                       and a link to the bot administrator.
    LAVA_ID_PROJECT= Specify the bot address in the links. When the project is created, write to this bot
            requesting to send the bot for moderation https://t.me/lava_support_bot
    YOOKASSA_SHOP_ID= Register with YooKassa and create an application there
    YOOKASSA_SECRET_KEY= Obtained in the same place as shop id
    CRYPTOMUS_KEY= Register and create an application here https://app.cryptomus.com/dashboard/business/ Payment API key
    CRYPTOMUS_UUID= Will appear after creating the application Merchant ID
    CRYPTO_BOT_API= Go to https://t.me/CryptoBot In the main menu, select CryptoPay -> Create Application. After creation, you need the API token
    REFERRAL_DAY= Number of days given to the user for each person who joins via referral link
    REFERRAL_PERCENT= Percentage of the amount the user receives when their referral tops up their balance
    MINIMUM_WITHDRAWAL_AMOUNT= Minimum withdrawal amount
    FONT_TEMPLATE= Allows you to set a custom font. Enter all characters of the Russian and English alphabet and numbers here, for example:
   
            АБВ𐌲ДЕЁЖЗИЙ𐌺ЛМНО𐌿РСТУФХЦԿШЩЪЫЬЭЮЯᥲδʙᴦдᥱёжɜᥙᥔκ᧘ʍн᧐ᥰρᥴᴛуɸхцчɯщъыь϶юя𝙰𝙱𝙲𝙳𝙴𝙵𝙶𝙷𝙸𝙹𝙺𝙻𝙼𝙽𝙾𝙿𝚀𝚁𝚂𝚃𝚄𝚅𝚆𝚇𝚈𝚉𝚊𝚋𝚌𝚍𝚎𝚏𝚐𝚑𝚒𝚓𝚔𝚕𝚖𝚗𝚘𝚙𝚚𝚛𝚜𝚝𝚞𝚟𝚠𝚡𝚢𝚣0123456789
               
                  If you leave this field empty, the standard Telegram font will be used
    FREE_SERVER=0 Set to 1 if you want to enable free servers for clients
    LIMIT_GB_FREE= Maximum GB for free servers
    CHECK_FOLLOW=0 Set to 1 if you want to enable channel subscription check to use the bot
    ID_CHANNEL= Enter the channel ID here. You can check the ID using this bot https://t.me/username_to_id_bot (Example: -1001345234356)
    LINK_CHANNEL= Enter the channel link here (Example: https://t.me/maketVerstka)
    NAME_CHANNEL= Enter the channel name here (Example: Layouts for Development)
    ATTENTION: FOR THE CHECK TO WORK, THE BOT MUST BE ADDED AS AN ADMIN TO THE CHANNEL, NO PERMISSIONS NEEDED
    SHOW_DONATE=1 Write 0 if you want to hide donations in the main menu
   
   
    #DataBase
    POSTGRES_DB=VPNHubBotDB - Database name, you can leave it unchanged
    POSTGRES_USER= Database username (DO NOT USE SPECIAL CHARACTERS)
    POSTGRES_PASSWORD= Database password (DO NOT USE SPECIAL CHARACTERS)
    PGADMIN_DEFAULT_EMAIL= Email for accessing the database management panel (DO NOT USE SPECIAL CHARACTERS)
    PGADMIN_DEFAULT_PASSWORD= Password for accessing the database management panel (DO NOT USE SPECIAL CHARACTERS)
    IMPORT_DB=0 Set to 1 if you want to transfer the database from the old bot to the new one
    The database should be placed in the bot/database/importBD folder

6. Go to BotFather and select /mybots, then your bot.
7. Go to Edit Bot - here you can set pictures and descriptions for the bot
8. Launch the bot (if you don't launch it from the bot folder, you'll get an error)

        sudo docker compose up -d

If you want to stop it, use:
        
       sudo docker compose down

9. To access the bot's admin panel, you need to enter the bot and click the button in the main menu

## Errors
In case of any errors, you can view them in the console using the command:

       docker compose logs -f

Or save them to a file and view them on your device:

       docker logs vpnhubbot-vpn_hub_bot-1 > bot_all.log 2>&1 &

## Editing
 
## If you want to change values in .env or replace images, follow these instructions:

1. Navigate to the bot folder:

       cd VPNHubBot

2. Stop the bot:

       sudo docker compose down

3. Make changes to .env or replace images

4. Launch the bot:

       sudo docker compose up -d

If you want to change the text in bot messages:

1. Navigate to the bot folder:

       cd VPNHubBot

2. Stop the bot:

       sudo docker compose down

3. Go to the locale folder. In this folder, there are ru, en, and similar folders. In these folders
are translation files named bot.po - you should modify the text in these files

4. After making changes to the text files, you need to apply the changes:

       sh compile_translations.sh

5. Update the images to launch the container:

        sudo docker compose build

6. Launch the bot:

       sudo docker compose up -d

You must repeat this algorithm for any changes to the files!

## Installing VPN VLESS on the Server

**Attention!**

**VLESS VPN has a wide range of settings,**
**the bot is configured to work with VLess + Reality**
Installation instructions for Vless + Reality:
1. Execute if installing on a new server and haven't done so before:

       apt update && apt install curl -y

2. Install XU-I panel:

       bash <(curl -Ls https://raw.githubusercontent.com/mhsanaei/3x-ui/master/install.sh)

3. Answer the questions asked by the script:
    ````
   Do you want to continue with the modification [y/n]? :y - type y
    Please set up the panel port:5555 - enter a port, any 4 digits
    Your panel port is:5555
   Please set up the web base path - just press Enter
4. After this, automatically generated login data will be displayed:
   Username: username
   Password: password
   WebBasePath: path

5. Access your web interface. In the browser address bar, type:

       http://vps_ip:5555/path

    *5555 is the port we entered during installation.
    *vps_ip is your server IP address
    *path is the one you received in the previous step
6. Go to **Connections**
7. Click **Add Connection**
    ````
    Check Reality protocol - check the box
    Click GET NEW KEY - bottom left
    Click Create
8. In settings, you can change the login, password, and webPath
if you want panel access without webPath, enter / in settings
   
As a result, a connection with one mandatory user will be created,
you can change its name to admin

If you want the panel to have an IP limit,
then execute these commands on the server:

    x-ui
    20
    1
After installation, go to the panel, then:
Control Panel - Xray Settings - Log - Access Log.
In the dropdown list, select ./access.log instead of none

## Installing ShadowSocks on the Server
Execute the first 6 steps from the Vless installation as they work on the same panel

1. Click **Add Connection**
    ````
    Select shadowsocks protocol
    Create
   
As a result, a connection with one mandatory user will be created,
you can change its name to admin

## Installing Outline on the Server

1. Execute if installing on a new server:

       apt update && apt install curl -y

2. Install Outline:

       sudo wget -qO- https://raw.githubusercontent.com/Jigsaw-Code/outline-server/master/src/server_manager/install_scripts/install_server.sh | bash

If necessary, you can install Docker separately before entering the 2nd command:

        sudo curl https://get.docker.com | sh

When the script finishes, it will display this text:
```
{ 
  "apiUrl": "https://0.0.0.0:0000/XXXXXXXXXXXX", 
  "certSha256": "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX" 
}
```
Be sure to save this to your computer,
this data will be needed by the bot in step 11.

## Adding a Server to the Bot

1. Go to `Locations`
2. Enter any location name, for example Finland
3. Select the created location -> VDS Management
4. Create a VDS in the selected location
5. In the VDS name, you can write a link to the hosting or just its name
6. Enter the server IP in the IP field
7. Enter the password for SSH access to the server in the Password field
8. Enter the maximum number of people on this server (depends on the server's internet speed)
9. Go to protocol management and add a new protocol
10. If you have free servers enabled, you need to select what type of protocol it will be
11. If you selected Outline, enter the data you saved during Outline installation
    (copy and paste directly with the brackets)
12. If you selected Vless or ShadowSocks, follow the instructions further,
    if your panel has a WebPath, enter it after the port as in the browser
    the address you enter in the bot should be identical to the address in the browser
13. Select HTTP as the connection type
14. Select Sanaei as the control panel
15. The connection ID can be viewed in the control panel,
    go to `Connections`, to the right of the + button will be a number, this is the connection ID
16. Enter the username you used to log in to the control panel
17. Enter the password you used to log in to the control panel
If you are connecting a server that previously had clients, you need to delete the old client connections

## Web Database Management Panel
## ATTENTION: ALL ACTIONS IN THE WEB PANEL ARE AT YOUR OWN RISK
## IF YOU DON'T KNOW WHAT YOU'RE DOING, IT'S BETTER NOT TO

1. Go to the address:

       http://vps_ip:5050/ (vps_ip - this is the IP address where the bot is installed)

2. Enter the email and password you specified in the .env file in the parameters and set the language to Russian:

       PGADMIN_DEFAULT_EMAIL and PGADMIN_DEFAULT_PASSWORD

3. Click add new server
4. Enter admin in the Name field
5. Go to the Connection tab
6. Enter in the "Server name/address" field:
   
       db_postgres

7. The "Port" field should have 5432
8. Enter the value from .env **POSTGRES_DB** in the "Maintenance database" field
9. Enter the value from .env **POSTGRES_USER** in the "Username" field
10. Enter the value from .env **POSTGRES_PASSWORD** in the "Password" field

## Done! The bot is installed, VPN is added, now you can use the bot
# Fork 🍴 to create yours 
# Star this Repo if you Liked it ⭐⭐⭐
 Happy Coding 😉 