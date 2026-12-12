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

    Wii_AppFactory.add_arcade_game(rom_file_title="1944")
    Wii_AppFactory.add_arcade_game(rom_file_title="19xx", app_name="19XX")
    Wii_AppFactory.add_arcade_game(rom_file_title="armwar")
    Wii_AppFactory.add_arcade_game(rom_file_title="avsp")
    Wii_AppFactory.add_arcade_game(rom_file_title="batcir")
    Wii_AppFactory.add_arcade_game(rom_file_title="choko")
    Wii_AppFactory.add_arcade_game(rom_file_title="csclub")
    Wii_AppFactory.add_arcade_game(rom_file_title="cybots", app_name="Cyberbots")
    Wii_AppFactory.add_arcade_game(
        rom_file_title="ddsom", app_name="Dungeons & Dragons 2"
    )
    Wii_AppFactory.add_arcade_game(
        rom_file_title="ddtod", app_name="Dungeons & Dragons 1"
    )
    Wii_AppFactory.add_arcade_game(rom_file_title="dimahoo")
    Wii_AppFactory.add_arcade_game(rom_file_title="dstlk", app_name="Darkstalkers")
    Wii_AppFactory.add_arcade_game(rom_file_title="ecofghtr")
    Wii_AppFactory.add_arcade_game(rom_file_title="gigawing")
    Wii_AppFactory.add_arcade_game(
        rom_file_title="hsf2", app_name="Hyper Street Fighter 2"
    )
    Wii_AppFactory.add_arcade_game(rom_file_title="jyangoku", app_name="Jyangokushi")
    Wii_AppFactory.add_arcade_game(rom_file_title="megaman2", app_name="Mega Man 2")
    # 跳过 mmancp2u，核心不支持
    Wii_AppFactory.add_arcade_game(rom_file_title="mmatrix", app_name="Mars Matrix")
    Wii_AppFactory.add_arcade_game(rom_file_title="mpang")
    Wii_AppFactory.add_arcade_game(rom_file_title="msh")
    Wii_AppFactory.add_arcade_game(
        rom_file_title="mshvsf", app_name="Marvel vs. Street Fighter"
    )
    Wii_AppFactory.add_arcade_game(rom_file_title="mvsc", app_name="Marvel vs. Capcom")
    Wii_AppFactory.add_arcade_game(rom_file_title="nwarr", app_name="Vampire Hunter 1")
    Wii_AppFactory.add_arcade_game(rom_file_title="progear")
    Wii_AppFactory.add_arcade_game(rom_file_title="pzloop2")
    # 跳过 qndream，日文游戏不推荐，不好玩
    Wii_AppFactory.add_arcade_game(rom_file_title="ringdest", app_name="Slam Masters 2")
    Wii_AppFactory.add_arcade_game(
        rom_file_title="sfa", app_name="Street Fighter Alpha"
    )
    Wii_AppFactory.add_arcade_game(rom_file_title="sfa2")
    Wii_AppFactory.add_arcade_game(rom_file_title="sfa3")
    Wii_AppFactory.add_arcade_game(rom_file_title="sfz2al")
    Wii_AppFactory.add_arcade_game(rom_file_title="sgemf", app_name="Super Gem Fighter")
    Wii_AppFactory.add_arcade_game(
        rom_file_title="spf2t", app_name="Super Puzzle Fighter"
    )
    Wii_AppFactory.add_arcade_game(
        rom_file_title="ssf2", app_name="Super Street Fighter 2"
    )
    Wii_AppFactory.add_arcade_game(
        rom_file_title="ssf2t", app_name="Super Street Fighter 2X"
    )
    Wii_AppFactory.add_arcade_game(rom_file_title="vhunt2", app_name="Vampire Hunter 2")
    Wii_AppFactory.add_arcade_game(rom_file_title="vsav", app_name="Vampire Savior 1")
    Wii_AppFactory.add_arcade_game(rom_file_title="vsav2", app_name="Vampire Savior 2")
    Wii_AppFactory.add_arcade_game(rom_file_title="xmcota", app_name="X-Men")
    Wii_AppFactory.add_arcade_game(rom_file_title="xmvsf")

    plugin_ra_app_configs = Wii_AppConfigs(
        app_name="RetroArch CPS-2",
        app_folder_base_name="cps2",
        rom=None,
    )
    plugin_ra_app_configs.long_description = (
        "- Emulator for CPS-2 games based on RetroArch Wii\n"
        "- Compatible with FB Alpha v0.2.97.29 ROM sets\n"
        "- Curated and organized by R-Sam"
    )

    plugin_ss_app_configs = Wii_AppConfigs(
        app_name="RA-SS CPS-2",
        app_folder_base_name="cps2",
        rom=None,
    )
    plugin_ss_app_configs.cfg_file_name = "main.cfg"
    plugin_ss_app_configs.long_description = (
        "- Emulator for CPS-2 games based on RA-SS Hexaeco\n"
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
                Wii_AppFactory.ra_app_white_list = []
                Wii_AppFactory.export_ra_apps(Platform.Wii_SD)

                plugin_ra_app_configs.platform = Platform.Wii_SD
                plugin_ra_app_configs.use_favorites_as_playlist = False
                playlist_configs = WiiFlow_Configs.create_playlist_configs(
                    Platform.Wii_SD
                )
                playlist_configs.boxarts_folder = None
                playlist_configs.logos_folder = None
                WiiRA_App(plugin_ra_app_configs, playlist_configs).export_all()

                # Wii_AppFactory.export_ss_apps(Platform.Wii_SD)
                # plugin_ss_app_configs.platform = Platform.Wii_SD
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
