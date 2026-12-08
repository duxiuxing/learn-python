# -- coding: UTF-8 --

from init_global_configs import Init_Global_Configs
from local_configs import LocalConfigs
from pathlib import Path
from ra_configs import Platform
from ra_configs import RA_Configs
from ra_playlist import RA_Playlist
from ra_playlist_configs import RA_PlaylistConfigs
from wii_app_configs import Wii_AppConfigs
from wii_app_factory import game_app_configs_list, Wii_AppFactory
from wii_ra_app import WiiRA_App
from wii_ra_configs import WiiRA_Configs
from wiiflow_configs import WiiFlow_Configs

if __name__ == "__main__":
    Init_Global_Configs()

    Wii_AppFactory.add_arcade_game_app_configs(
        rom_file_title="jojo", app_name="JoJo's Venture 1", remap="jojo"
    )
    Wii_AppFactory.add_arcade_game_app_configs(
        rom_file_title="jojoba", app_name="JoJo's Venture 2", remap="jojo"
    )
    Wii_AppFactory.add_arcade_game_app_configs(rom_file_title="redearth")
    Wii_AppFactory.add_arcade_game_app_configs(
        rom_file_title="sfiii", app_name="Street Fighter 3.1"
    )
    Wii_AppFactory.add_arcade_game_app_configs(
        rom_file_title="sfiii2", app_name="Street Fighter 3.2"
    )
    Wii_AppFactory.add_arcade_game_app_configs(
        rom_file_title="sfiii3", app_name="Street Fighter 3.3"
    )

    plugin_app_configs = Wii_AppConfigs(
        app_name="RetroArch CPS-3",
        app_folder_base_name="cps3",
        rom=None,
    )
    plugin_app_configs.long_description = (
        "- Emulator for CPS-3 games based on RetroArch\n"
        "- Based on a snapshot of the FB Alpha codebase from 2012\n"
        "- Compatible with FB Alpha v0.2.97.29 ROM sets"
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
            "\n1. 导出 ROM 文件\n"
            "2. 导出 App 到 wii-apps-sd\n"
            f"3. 创建 Wii Channel 使用的 .dol 文件\n"
            "其他输入表示退出"
        )
        user_input = input("请输入操作的序号 > ")
        device = None
        try:
            number = int(user_input)
            if number == 1:
                # 导出 ROM 文件
                roms_dir = LocalConfigs.export_to_directory.joinpath(
                    RA_Configs.roms_relative_directory[Platform.Wii_SD]
                )
                RA_Playlist(
                    WiiFlow_Configs.create_playlist_configs(Platform.Wii_SD)
                ).export_rom_files(roms_dir)
            elif number == 2:
                # 导出 App
                Wii_AppFactory.export_game_ra_apps(Platform.Wii_SD)

                plugin_app_configs.platform = Platform.Wii_SD
                plugin_app_configs.use_favorites_as_playlist = True
                playlist_configs = WiiFlow_Configs.create_playlist_configs(
                    Platform.Wii_SD
                )
                playlist_configs.boxarts_folder = None
                playlist_configs.logos_folder = None
                WiiRA_App(plugin_app_configs, playlist_configs).export_all()
            elif number == 3:
                # 创建 .dol 文件
                for app_configs in game_app_configs_list:
                    WiiRA_App(app_configs).create_forwarder_dol()
                WiiRA_App(plugin_app_configs).create_forwarder_dol()
            else:
                break
        except ValueError:
            break
