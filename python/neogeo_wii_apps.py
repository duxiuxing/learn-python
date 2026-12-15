# -- coding: UTF-8 --

from init_global_configs import Init_Global_Configs
from local_configs import LocalConfigs
from pathlib import Path
from ra_configs import Platform, RA_Configs
from ra_playlist import RA_Playlist
from ra_playlist_configs import RA_PlaylistConfigs
from wii_app_configs import Wii_AppConfigs
from wii_app_factory import Wii_AppFactory
from wii_ra_app import WiiRA_App
from wii_ss_app import WiiSS_App
from wiiflow_configs import WiiFlow_Configs

if __name__ == "__main__":
    Init_Global_Configs()

    # #
    Wii_AppFactory.add_arcade_game(rom_file_title="2020bb")
    Wii_AppFactory.add_arcade_game(rom_file_title="3countb")
    # A
    Wii_AppFactory.add_arcade_game(rom_file_title="alpham2")
    Wii_AppFactory.add_arcade_game(rom_file_title="androdun")
    Wii_AppFactory.add_arcade_game(rom_file_title="aodk")
    Wii_AppFactory.add_arcade_game(rom_file_title="aof")
    Wii_AppFactory.add_arcade_game(rom_file_title="aof2")
    Wii_AppFactory.add_arcade_game(rom_file_title="aof3")
    Wii_AppFactory.add_arcade_game(rom_file_title="sonicwi2")
    Wii_AppFactory.add_arcade_game(rom_file_title="sonicwi3")
    # B
    Wii_AppFactory.add_arcade_game(rom_file_title="b2buster")
    Wii_AppFactory.add_arcade_game(rom_file_title="bakatono", app_name="Mahjong 3")
    Wii_AppFactory.add_arcade_game(rom_file_title="bangbead")
    Wii_AppFactory.add_arcade_game(rom_file_title="bjourney")
    Wii_AppFactory.add_arcade_game(rom_file_title="blazstar")
    Wii_AppFactory.add_arcade_game(rom_file_title="breakers")
    Wii_AppFactory.add_arcade_game(rom_file_title="breakrev")
    Wii_AppFactory.add_arcade_game(rom_file_title="bstars")
    Wii_AppFactory.add_arcade_game(rom_file_title="bstars2")
    Wii_AppFactory.add_arcade_game(rom_file_title="burningf")
    Wii_AppFactory.add_arcade_game(rom_file_title="flipshot")
    # C
    Wii_AppFactory.add_arcade_game(rom_file_title="crsword")
    Wii_AppFactory.add_arcade_game(rom_file_title="ctomaday")
    Wii_AppFactory.add_arcade_game(rom_file_title="cyberlip")
    Wii_AppFactory.add_arcade_game(rom_file_title="marukodq")
    # D
    Wii_AppFactory.add_arcade_game(rom_file_title="doubledr")
    # E
    Wii_AppFactory.add_arcade_game(rom_file_title="eightman")
    # F
    Wii_AppFactory.add_arcade_game(rom_file_title="fatfursp")
    Wii_AppFactory.add_arcade_game(rom_file_title="fatfury1")
    Wii_AppFactory.add_arcade_game(rom_file_title="fatfury2")
    Wii_AppFactory.add_arcade_game(rom_file_title="fatfury3")
    Wii_AppFactory.add_arcade_game(rom_file_title="fbfrenzy")
    Wii_AppFactory.add_arcade_game(rom_file_title="fightfev")
    Wii_AppFactory.add_arcade_game(rom_file_title="kabukikl")
    # M
    # add_arcade_game(rom_file_title="magdrop2")
    # add_arcade_game(rom_file_title="magdrop3")
    # add_arcade_game(rom_file_title="maglord")
    # add_arcade_game(rom_file_title="mahretsu", app_name="Mahjong 2")
    # add_arcade_game(rom_file_title="miexchng")
    # add_arcade_game(rom_file_title="minasan", app_name="Mahjong 1")
    # add_arcade_game(rom_file_title="mslug", app_name="Metal Slug")
    # add_arcade_game(rom_file_title="mslug2", app_name="Metal Slug 2")
    # add_arcade_game(rom_file_title="mutnat")

    Wii_AppFactory.add_arcade_game(
        rom_file_title="samsho", app_name="Samurai Shodown 1"
    )

    Wii_AppFactory.add_arcade_game(
        rom_file_title="samsho2", app_name="Samurai Shodown 2"
    )

    Wii_AppFactory.add_arcade_game(
        rom_file_title="samsho3", app_name="Samurai Shodown 3"
    )

    Wii_AppFactory.add_arcade_game(
        rom_file_title="samsho4", app_name="Samurai Shodown 4"
    )

    Wii_AppFactory.add_arcade_game(
        rom_file_title="samsho5", app_name="Samurai Shodown 5"
    )

    Wii_AppFactory.add_arcade_game(
        rom_file_title="samsh5sp", app_name="Samurai Shodown 5 SP"
    )

    plugin_ra_app_configs = Wii_AppConfigs(
        app_name="RetroArch Neo Geo",
        app_folder_base_name="neogeo",
        rom=None,
    )
    plugin_ra_app_configs.long_description = (
        "- Emulator for Neo Geo games based on RetroArch Wii\n"
        "- Compatible with FB Alpha v0.2.97.29 ROM sets\n"
        "- Only supports ROM files smaller than 23 MB\n"
        "- Collected and organized by R-Sam"
    )

    plugin_ss_app_configs = Wii_AppConfigs(
        app_name="RA-SS Neo Geo",
        app_folder_base_name="neogeo",
        rom=None,
    )
    plugin_ss_app_configs.cfg_file_name = "main.cfg"
    plugin_ss_app_configs.long_description = (
        "- Emulator for Neo Geo games based on RA-SS Hexaeco\n"
        "- Compatible with FB Alpha v0.2.97.29 ROM sets\n"
        "- Only supports ROM files smaller than 23 MB\n"
        "- Collected and organized by R-Sam\n"
        "- Thanks so much to RunningSnakes\n"
        "  for sharing the SS-Hexaeco Mod 2025.7z"
    )

    while True:
        export_to_dir = LocalConfigs.export_to_directory
        print(f"\n即将导出 Wii App 到目标文件夹\n默认目标文件夹路径：{export_to_dir}")
        user_input = input("请确认目标文件夹路径，使用默认路径请直接按回车 > ")
        if len(user_input) > 0:
            export_to_dir = Path(user_input)

        if export_to_dir.exists() and export_to_dir.is_dir():
            LocalConfigs.export_to_directory = export_to_dir
        else:
            print(f"【错误】无效的文件夹路径：{export_to_dir}")
            continue

        print(
            f"\n1. 创建 Wii Channel 使用的 .dol 文件\n"
            "2. 导出 App 到 wii-apps-sd\n"
            "3. 导出 App 到 wii-ss-apps-usb\n"
            "其他输入表示退出"
        )
        user_input = input("请输入操作的序号 > ")
        device = None
        try:
            number = int(user_input)
            if number == 1:
                # 创建 .dol 文件
                for app_configs in Wii_AppFactory.all_app_configs_list:
                    WiiRA_App(app_configs).create_forwarder_dol()
                WiiRA_App(plugin_ra_app_configs).create_forwarder_dol()
            elif number == 2:
                # 导出 App 到 SD
                # Wii_AppFactory.ra_app_white_list = [""]
                # Wii_AppFactory.export_ra_apps(Platform.Wii_SD)

                plugin_ra_app_configs.platform = Platform.Wii_SD
                plugin_ra_app_configs.use_favorites_as_playlist = False
                playlist_configs = WiiFlow_Configs.create_playlist_configs(
                    Platform.Wii_SD
                )
                playlist_configs.boxarts_folder = None
                playlist_configs.logos_folder = None
                # WiiRA_App(plugin_ra_app_configs, playlist_configs).export_all()

                Wii_AppFactory.ss_app_white_list = ["samsho3", "samsho4", "samsho5", "samsh5sp"]
                Wii_AppFactory.export_ss_apps(Platform.Wii_SD)
                plugin_ss_app_configs.platform = Platform.Wii_SD
                # WiiSS_App(plugin_ss_app_configs).export_all()
            elif number == 3:
                # 导出 App 到 USB
                Wii_AppFactory.export_ss_apps(Platform.Wii_USB)
                plugin_ss_app_configs.platform = Platform.Wii_USB
                WiiSS_App(plugin_ss_app_configs).export_all()
            else:
                break
        except ValueError:
            break
