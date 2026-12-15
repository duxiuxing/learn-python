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
    Wii_AppFactory.add_arcade_game(rom_file_title="cawing")

    Wii_AppFactory.add_arcade_game(
        rom_file_title="forgottnue", app_folder_base_name="forgottn"
    )

    Wii_AppFactory.add_arcade_game(rom_file_title="sf2ce")

    plugin_ss_app_configs = Wii_AppConfigs(
        app_name="RA-SS FBNeo",
        app_folder_base_name="fbneo",
        rom=None,
    )
    plugin_ss_app_configs.cfg_file_name = "main.cfg"
    plugin_ss_app_configs.long_description = (
        "- Not the full version of FBNeo Emulator\n"
        "- Only supports ROM files on Cave, CPS-1 and CPS-2\n"
        "- Curated and organized by R-Sam\n"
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
                    if app_configs.rom.file_title == "forgottnue":
                        continue
                    WiiRA_App(app_configs).create_forwarder_dol()
                WiiRA_App(plugin_ss_app_configs).create_forwarder_dol()
            elif number == 2:
                # 导出 App 到 SD
                Wii_AppFactory.export_ss_apps(Platform.Wii_SD)
                plugin_ss_app_configs.platform = Platform.Wii_SD
                WiiSS_App(plugin_ss_app_configs).export_all()
            elif number == 3:
                # 导出 App 到 USB
                Wii_AppFactory.export_ss_apps(Platform.Wii_USB)
                plugin_ss_app_configs.platform = Platform.Wii_USB
                WiiSS_App(plugin_ss_app_configs).export_all()
            else:
                break
        except ValueError:
            break
