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

    rmp_1941 = "1941"
    rmp_ffight = "ffight"

    Wii_AppFactory.add_arcade_game(rom_file_title="1941", remap=rmp_1941)
    Wii_AppFactory.add_arcade_game(rom_file_title="3wonders", remap=rmp_ffight)
    Wii_AppFactory.add_arcade_game(rom_file_title="captcomm", remap=rmp_ffight)
    # 跳过 cawing，核心不支持
    # 跳过 cworld2j，日文游戏不推荐，不好玩
    Wii_AppFactory.add_arcade_game(rom_file_title="dino", remap=rmp_ffight)
    Wii_AppFactory.add_arcade_game(rom_file_title="dynwar", remap=rmp_ffight)
    Wii_AppFactory.add_arcade_game(rom_file_title="ffight", remap=rmp_ffight)
    # 跳过 forgottn，核心不支持
    Wii_AppFactory.add_arcade_game(rom_file_title="ghouls")
    Wii_AppFactory.add_arcade_game(rom_file_title="knights", remap=rmp_ffight)
    Wii_AppFactory.add_arcade_game(rom_file_title="kod", remap=rmp_ffight)
    Wii_AppFactory.add_arcade_game(
        rom_file_title="mbombrd", app_name="Slam Masters 1 Duo"
    )
    # 跳过 megaman，洛克人 力量之战(CPS-1版)不推荐，CPS-2版才是首选
    Wii_AppFactory.add_arcade_game(rom_file_title="mercs")
    Wii_AppFactory.add_arcade_game(
        rom_file_title="msword", app_name="Magic Sword", remap=rmp_ffight
    )
    Wii_AppFactory.add_arcade_game(rom_file_title="mtwins")
    Wii_AppFactory.add_arcade_game(rom_file_title="nemo")
    Wii_AppFactory.add_arcade_game(rom_file_title="pang3")
    Wii_AppFactory.add_arcade_game(rom_file_title="pnickj")
    Wii_AppFactory.add_arcade_game(rom_file_title="punisher", remap=rmp_ffight)
    # 跳过 qad，日文游戏不推荐，不好玩
    # 跳过 qtono2j，日文游戏不推荐，不好玩
    Wii_AppFactory.add_arcade_game(rom_file_title="sf2", app_name="Street Fighter 2")
    Wii_AppFactory.add_arcade_game(
        rom_file_title="sf2ce", app_name="Street Fighter 2' CE"
    )
    Wii_AppFactory.add_arcade_game(
        rom_file_title="sf2hf", app_name="Street Fighter 2' HF"
    )
    # 跳过 sfzch，少年街霸(CPS-1版)不推荐，CPS-2版才是首选
    Wii_AppFactory.add_arcade_game(rom_file_title="slammast", app_name="Slam Masters 1")
    Wii_AppFactory.add_arcade_game(rom_file_title="strider")
    Wii_AppFactory.add_arcade_game(rom_file_title="unsquad")
    Wii_AppFactory.add_arcade_game(rom_file_title="varth", app_name="Varth")
    Wii_AppFactory.add_arcade_game(rom_file_title="willow")
    Wii_AppFactory.add_arcade_game(rom_file_title="wof", remap=rmp_ffight)

    plugin_ra_app_configs = Wii_AppConfigs(
        app_name="RetroArch CPS-1",
        app_folder_base_name="cps1",
        rom=None,
    )
    plugin_ra_app_configs.long_description = (
        "- Emulator for CPS-1 games based on RetroArch Wii\n"
        "- Compatible with FB Alpha v0.2.97.29 ROM sets\n"
        "- Curated and organized by R-Sam"
    )

    plugin_ss_app_configs = Wii_AppConfigs(
        app_name="RA-SS CPS-1",
        app_folder_base_name="cps1",
        rom=None,
    )
    plugin_ss_app_configs.cfg_file_name = "main.cfg"
    plugin_ss_app_configs.long_description = (
        "- Emulator for CPS-1 games based on RA-SS Hexaeco\n"
        "- Compatible with FB Alpha v0.2.97.29 ROM sets\n"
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
                    WiiRA_App(app_configs).create_forwarder_dol()
                WiiRA_App(plugin_ra_app_configs).create_forwarder_dol()
            elif number == 2:
                # 导出 App 到 SD
                Wii_AppFactory.ra_app_white_list = ["1941"]
                Wii_AppFactory.export_ra_apps(Platform.Wii_SD)

                plugin_ra_app_configs.platform = Platform.Wii_SD
                plugin_ra_app_configs.use_favorites_as_playlist = False
                playlist_configs = WiiFlow_Configs.create_playlist_configs(
                    Platform.Wii_SD
                )
                playlist_configs.boxarts_folder = None
                playlist_configs.logos_folder = None
                WiiRA_App(plugin_ra_app_configs, playlist_configs).export_all()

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
