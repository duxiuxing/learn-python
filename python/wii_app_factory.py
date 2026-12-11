# -- coding: UTF-8 --

from ra_configs import Platform
from wii_app_configs import Wii_AppConfigs
from wii_ra_app import WiiRA_App
from wii_ra_configs import WiiRA_Configs
from wii_ra_vm_app import WiiRA_VM_App
from wii_ss_app import WiiSS_App
from wii_ss_configs import WiiSS_Configs
from wiiflow_configs import WiiFlow_Configs
from wiiflow_game import WiiFlow_Game
from wiiflow_games_db import WiiFlow_GamesDB
from wiiflow_rom import WiiFlow_Rom
from wiiflow_roms_db import WiiFlow_RomsDB


class Wii_AppFactory:
    all_app_configs_list = []

    ra_app_black_list = None
    ra_app_white_list = None

    ss_app_black_list = None
    ss_app_white_list = None

    @staticmethod
    def add_arcade_game(
        rom_file_title: str,
        app_name: str | None = None,
        app_folder_base_name: str | None = None,
        remap: str | None = None,
    ):
        rom = WiiFlow_RomsDB.query_rom(rom_file_title=rom_file_title)
        game = WiiFlow_GamesDB.query_game(rom.game_id)
        if app_name is None:
            app_name = game.name
        elif app_name == game.name:
            print(f"【提示】{rom.file_title} App 无需指定 app_name")

        if app_folder_base_name is None:
            app_folder_base_name = rom_file_title

        app_configs = Wii_AppConfigs(
            app_name=app_name,
            app_folder_base_name=app_folder_base_name,
            rom=rom,
            remap=remap,
        )
        Wii_AppFactory.all_app_configs_list.append(app_configs)

    @staticmethod
    def add_console_game(rom_file_title: str, app_folder_base_name: str):
        rom = WiiFlow_RomsDB.query_rom(rom_file_title=rom_file_title)
        game = WiiFlow_GamesDB.query_game(rom.game_id)

        app_configs = Wii_AppConfigs(
            app_name=rom_file_title, app_folder_base_name=app_folder_base_name, rom=rom
        )
        Wii_AppFactory.all_app_configs_list.append(app_configs)

    @staticmethod
    def export_ra_apps(platform: Platform):
        for app_configs in Wii_AppFactory.all_app_configs_list:
            app_configs.platform = platform
            ra_app = WiiRA_App(app_configs)

            if (
                Wii_AppFactory.ra_app_white_list is not None
                and app_configs.rom.file_title not in Wii_AppFactory.ra_app_white_list
            ):
                ra_app.export_remap_file()
                continue

            if (
                Wii_AppFactory.ra_app_black_list is not None
                and app_configs.rom.file_title in Wii_AppFactory.ra_app_black_list
            ):
                ra_app.export_remap_file()
                continue

            ra_app.export_all()

    @staticmethod
    def export_ra_vm_apps(platform: Platform):
        for app_configs in Wii_AppFactory.all_app_configs_list:
            app_configs.cfg_file_name = (
                f"{app_configs.rom.file_title.ljust(9, '_')}.cfg"
            )
            app_configs.platform = platform
            playlist_configs = WiiFlow_Configs.create_playlist_configs(
                platform,
                rom_file_title_list=[app_configs.rom.file_title],
            )
            playlist_configs.boxarts_folder = None
            playlist_configs.logos_folder = None
            WiiRA_VM_App(app_configs, playlist_configs).export_all()

    @staticmethod
    def export_ss_apps(platform: Platform):
        for app_configs in Wii_AppFactory.all_app_configs_list:
            if (
                Wii_AppFactory.ss_app_white_list is not None
                and app_configs.rom.file_title not in Wii_AppFactory.ss_app_white_list
            ):
                continue

            if (
                Wii_AppFactory.ss_app_black_list is not None
                and app_configs.rom.file_title in Wii_AppFactory.ss_app_black_list
            ):
                continue

            app_configs.cfg_file_name = f"{app_configs.rom.file_title}.cfg"
            app_configs.platform = platform
            WiiSS_App(app_configs).export_all()

    @staticmethod
    def export_game_ss_vm_apps(platform: Platform):
        WiiSS_Configs.settings_dict["system_directory"] = (
            f"{WiiRA_Configs.wii_data_directory(platform)}/system"
        )
        for app_configs in Wii_AppFactory.all_app_configs_list:
            app_configs.cfg_file_name = f"{app_configs.rom.file_title}.cfg"
            app_configs.platform = platform
            WiiSS_App(app_configs).export_all()
