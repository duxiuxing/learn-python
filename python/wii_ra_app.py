# -- coding: UTF-8 --

from game import Game
from games_db import GamesDB
from helper import Helper
from local_configs import LocalConfigs
from logo import Logo
from pathlib import Path
from PIL import Image
from ra_configs import Platform
from ra_configs import RA_Configs
from ra_playlist import RA_Playlist
from ra_playlist_configs import RA_PlaylistConfigs
from ra_playlist_item import RA_PlaylistItem
from resource_file_helper import ResourceFileHelper
from rom import Rom
from wii_app_configs import Wii_AppConfigs
from wii_ra_configs import WiiRA_Configs
from wiiflow_configs import WiiFlow_Configs
from wiiflow_game import WiiFlow_Game
from wiiflow_games_db import WiiFlow_GamesDB
from wiiflow_rom import WiiFlow_Rom
from wiiflow_roms_db import WiiFlow_RomsDB


class WiiRA_App:
    @staticmethod
    def create_icon_png(app_configs: Wii_AppConfigs, icon_png_path: Path):
        game = Game(id=None, en_title=app_configs.app_name, zhcn_title=None)
        src_icon_png_path = ResourceFileHelper.compute_game_media_file_path(
            game, "logo", ".png"
        )
        if not src_icon_png_path.exists():
            game = GamesDB.query_game(game_id=app_configs.rom.game_id)
            src_icon_png_path = ResourceFileHelper.compute_game_media_file_path(
                game, "logo", ".png"
            )
            if not src_icon_png_path.exists():
                print(f"【错误】无效的源文件 {src_icon_png_path}")
                return

        icon_png = Image.new("RGBA", (128, 48), (0, 0, 0, 0))
        logo = Logo.resize(
            src_icon_png_path,
            max_width=icon_png.width,
            max_height=icon_png.height,
        )
        x_offset = int((icon_png.width - logo.width) / 2)
        y_offset = int((icon_png.height - logo.height) / 2)
        icon_png.paste(logo, (x_offset, y_offset), mask=logo)
        icon_png.save(icon_png_path)

    def __init__(
        self,
        app_configs: Wii_AppConfigs,
        playlist_configs: RA_PlaylistConfigs | None = None,
    ):
        self.app_configs = app_configs
        self.playlist_configs = playlist_configs

    def app_folder_name(self):
        plugin_name = WiiFlow_Configs.plugin_name.lower()
        if plugin_name == self.app_configs.app_folder_base_name:
            return f"{self.app_configs.platform.drive}-{plugin_name}"
        else:
            return f"{self.app_configs.platform.drive}-{plugin_name}-{self.app_configs.app_folder_base_name}"

    def win_app_directory(self) -> Path:
        return LocalConfigs.export_to_directory.joinpath(
            f"apps\\{self.app_folder_name()}"
        )

    def wii_app_directory(self) -> str:
        return f"{self.app_configs.platform.drive}:/apps/{self.app_folder_name()}"

    # 拷贝 boot.dol，如果是模拟器 App 还要拷贝 core 和 info 文件
    def export_core_files(self):
        src_dir = WiiRA_Configs.repository_directory()
        src_core_file_path = src_dir.joinpath(WiiRA_Configs.core_file_name)

        if self.playlist_configs is not None:
            src_core_info_file_path = src_dir.joinpath(
                f"info\\{WiiRA_Configs.core_info_file_name}"
            )
            dst_info_dir = self.win_app_directory().joinpath("info")
            Helper.copy_file_to_directory(src_core_info_file_path, dst_info_dir)
            Helper.copy_file_to_directory(src_core_file_path, self.win_app_directory())

        Helper.copy_file_if_not_exist(
            src_core_file_path, self.win_app_directory().joinpath("boot.dol")
        )

    def export_icon_png(self):
        dst_icon_png_path = self.win_app_directory().joinpath("icon.png")
        if dst_icon_png_path.exists() and dst_icon_png_path.is_file():
            dst_icon_png_path.unlink()

        src_icon_png_path = LocalConfigs.repository_directory.joinpath(
            f"wii\\apps\\{self.app_configs.app_folder_base_name}\\icon.png",
        )
        if src_icon_png_path.exists():
            Helper.copy_file_if_not_exist(src_icon_png_path, dst_icon_png_path)
            return

        WiiRA_App.create_icon_png(self.app_configs, dst_icon_png_path)

    def export_meta_xml(self):
        dst_meta_xml_path = self.win_app_directory().joinpath("meta.xml")
        if dst_meta_xml_path.exists() and dst_meta_xml_path.is_file():
            dst_meta_xml_path.unlink()

        src_meta_xml_path = LocalConfigs.repository_directory.joinpath(
            f"wii\\apps\\{self.app_configs.app_folder_base_name}\\meta-{self.app_configs.platform.drive}.xml",
        )
        if src_meta_xml_path.exists():
            Helper.copy_file_if_not_exist(src_meta_xml_path, dst_meta_xml_path)
            return

        with open(dst_meta_xml_path, "w", encoding="utf-8") as xml_file:
            xml_file.write('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n')
            xml_file.write('<app version="1">\n')
            app_name = self.app_configs.app_name.replace("&", "&amp;")
            xml_file.write(f"  <name>{app_name}</name>\n")
            xml_file.write("  <author>Libretro &amp; R-Sam</author>\n")
            xml_file.write(
                f"  <version>{WiiRA_Configs.version}-{self.app_configs.platform.drive.upper()}</version>\n"
            )
            xml_file.write(
                f"  <release_date>{WiiRA_Configs.release_date}</release_date>\n"
            )
            xml_file.write(
                f"  <short_description>{self.app_configs.short_description}</short_description>\n"
            )
            xml_file.write(f"  <long_description>{self.app_configs.long_description}")

            lower_plugin_name = WiiFlow_Configs.plugin_name.lower()
            website = WiiFlow_Configs.website
            if website is None:
                xml_file.write("</long_description>\n")
            else:
                xml_file.write(f"\n\nWebsite: {website}</long_description>\n")
            xml_file.write("  <ahb_access/>\n")

            if self.app_configs.rom is not None:
                xml_file.write("  <arguments>\n")
                xml_file.write(
                    f"    <arg>{self.app_configs.wii_roms_directory()}</arg>\n"
                )
                rom_file_name = self.app_configs.rom.file_name().replace("&", "&amp;")
                xml_file.write(f"    <arg>{rom_file_name}</arg>\n")
                xml_file.write("  </arguments>\n")

            xml_file.write("</app>\n")

    def settings_dict(self):
        app_dir = self.wii_app_directory()
        data_dir = WiiRA_Configs.wii_data_directory(self.app_configs.platform)

        settings_list = [
            # 游戏画面宽高比：0=4:3 1=16:9 22=Core provided
            'aspect_ratio_index = "0"',
            # 分辨率：0=默认 24=384x448 30=640x448
            # 各个机种的分辨率不一定相同，可通过 WiiRA_Configs.settings_dict 指定
            'current_resolution_id = "0"',
            # 菜单界面宽高比：11=Auto
            'rgui_aspect_ratio = "11"',
            # 配色：29=Tango Dark
            'rgui_menu_color_theme = "29"',
            # 目录相关的设置
            f'playlist_directory = "{app_dir}/playlists"',
            f'rgui_config_directory = "{data_dir}/config"',
            f'thumbnails_directory = "{data_dir}/thumbnails"',
            # 在游戏列表显示缩略图
            'menu_thumbnails = "2"',
            'menu_left_thumbnails = "1"',
            'rgui_inline_thumbnails = "true"',
            # 在游戏过程中使用手柄的左摇杆
            'input_max_users = "4"',
            'input_player1_analog_dpad_mode = "3"',
            'input_player2_analog_dpad_mode = "3"',
            'input_player3_analog_dpad_mode = "3"',
            'input_player4_analog_dpad_mode = "3"',
            # 菜单快捷键：右摇杆的下
            'input_menu_toggle_axis = "+3"',
            # 菜单快捷组合键：十字键的下+Z
            'input_menu_toggle_gamepad_combo = "9"',
            # 加载进度快捷键：右摇杆的上
            'input_load_state_axis = "-3"',
            # 上一个存档槽位：右摇杆的左
            'input_state_slot_decrease_axis = "-2"',
            # 下一个存档槽位：右摇杆的右
            'input_state_slot_increase_axis = "+2"',
            'menu_swap_ok_cancel_buttons = "false"',
            # 精简 MAIN MENU 界面
            'content_show_netplay = "false"',
            'menu_show_load_content = "false"',
            'menu_show_load_core = "false"',
            'menu_show_configurations = "false"',
            'menu_show_information = "false"',
            # 精简 PLAYLISTS 界面
            'content_show_add_entry = "0"',
            'content_show_explore = "false"',
            'playlist_entry_rename = "false"',
            # 精简游戏的快捷菜单界面
            'menu_show_latency = "false"',
            'menu_show_overlays = "false"',
            'menu_show_rewind = "false"',
            'quick_menu_show_cheats = "false"',
            'quick_menu_show_download_thumbnails = "false"',
            'quick_menu_show_options = "false"',
            'quick_menu_show_save_content_dir_overrides = "false"',
            'quick_menu_show_save_core_overrides = "false"',
            'quick_menu_show_save_game_overrides = "false"',
            'quick_menu_show_set_core_association = "false"',
            'quick_menu_show_reset_core_association = "false"',
            'quick_menu_show_start_recording = "false"',
            'quick_menu_show_start_streaming = "false"',
            'quick_menu_show_undo_save_load_state = "false"',
            # 其他
            f'assets_directory = "{data_dir}/assets"',
            f'audio_filter_dir = "{data_dir}/filters/audio"',
            f'cheat_database_path = "{data_dir}/cheats"',
            f'content_favorites_path = "{app_dir}/playlists/builtin/content_favorites.lpl"',
            f'content_history_path = "{app_dir}/playlists/builtin/content_history.lpl"',
            f'content_image_history_path = "{app_dir}/playlists/builtin/content_image_history.lpl"',
            f'content_music_history_path = "{app_dir}/playlists/builtin/content_music_history.lpl"',
            f'content_video_history_path = "{app_dir}/playlists/builtin/content_video_history.lpl"',
            f'joypad_autoconfig_dir = "{data_dir}/autoconfig"',
            f'libretro_directory = "{app_dir}"',
            f'libretro_info_path = "{app_dir}/info"',
            f'log_dir = "{data_dir}/logs"',
            f'osk_overlay_directory = "{data_dir}/overlays/keyboards"',
            f'overlay_directory = "{data_dir}/overlays"',
            f'savefile_directory = "{data_dir}/savefiles"',
            f'savestate_directory = "{data_dir}/savestates"',
            f'system_directory = "{data_dir}/system"',
            f'video_filter_dir = "{data_dir}/filters/video"',
            # 刷新率一律填 60
            'crt_video_refresh_rate = "60.000000"',
            'video_refresh_rate = "60.000000"',
            # 提高性能
            'content_runtime_log = "false"',
            'savestate_file_compression = "false"',
        ]

        if self.app_configs.rom is not None:
            settings_list.append('content_show_favorites = "false"')
            settings_list.append('content_show_history = "false"')
            settings_list.append('content_show_playlists = "false"')
            settings_list.append('menu_show_restart_retroarch = "false"')
            settings_list.append('playlist_entry_remove_enable = "2"')
            settings_list.append('quick_menu_show_add_to_favorites = "false"')
            settings_list.append('quit_on_close_content = "2"')
        elif self.app_configs.use_favorites_as_playlist:
            settings_list.append('content_show_favorites = "true"')
            settings_list.append('content_show_history = "false"')
            settings_list.append('content_show_playlists = "false"')
            settings_list.append('menu_show_restart_retroarch = "true"')
            settings_list.append('playlist_entry_remove_enable = "2"')
            settings_list.append('quick_menu_show_add_to_favorites = "false"')
            settings_list.append('quit_on_close_content = "0"')
        else:
            settings_list.append('content_show_favorites = "true"')
            settings_list.append('content_show_history = "true"')
            settings_list.append('content_show_playlists = "true"')
            settings_list.append('menu_show_restart_retroarch = "true"')
            settings_list.append('playlist_entry_remove_enable = "1"')
            settings_list.append('quick_menu_show_add_to_favorites = "true"')
            settings_list.append('quit_on_close_content = "0"')

        for key, value in WiiRA_Configs.settings_dict.items():
            line = f'{key} = "{value}"'
            settings_list.append(line)

        dict_ret = {}
        for line in settings_list:
            key = line[: line.find("=")]
            dict_ret[key] = line

        return dict_ret

    def cfg_file_path(self) -> Path:
        return self.win_app_directory().joinpath("retroarch.cfg")

    def export_cfg_file(self):
        dst_cfg_file_path = self.cfg_file_path()
        if dst_cfg_file_path.exists() and dst_cfg_file_path.is_file():
            dst_cfg_file_path.unlink()

        with open(dst_cfg_file_path, "w", encoding="utf-8") as dst_file:
            src_cfg_file_path = WiiRA_Configs.repository_directory().joinpath(
                WiiRA_Configs.template_cfg_file_name,
            )
            with open(src_cfg_file_path, "r", encoding="utf-8") as src_file:
                line = src_file.readline()
                while line:
                    for key, value in self.settings_dict().items():
                        if line.startswith(key):
                            line = value + "\n"
                            break
                    dst_file.write(line)
                    line = src_file.readline()

    def core_file_wii_path(self):
        return f"{self.wii_app_directory()}/{WiiRA_Configs.core_file_name}"

    def export_playlist(self):
        if self.playlist_configs is None:
            return

        lpl_file_path = self.win_app_directory().joinpath(
            f"playlists\\{self.playlist_configs.item_db_name}",
        )
        if self.app_configs.use_favorites_as_playlist:
            lpl_file_path = self.win_app_directory().joinpath(
                f"playlists\\builtin\\content_favorites.lpl"
            )

        if not Helper.verify_exist_directory_ex(lpl_file_path.parent):
            print(f"【错误】无效的目标文件 {lpl_file_path}")
            return
        if lpl_file_path.exists() and lpl_file_path.is_file():
            lpl_file_path.unlink()

        self.playlist_configs.head = (
            "{\n"
            '  "version": "1.5",\n'
            f'  "default_core_path": "{self.core_file_wii_path()}",\n'
            f'  "default_core_name": "{WiiRA_Configs.core_name}",\n'
            '  "label_display_mode": 0,\n'
            '  "right_thumbnail_mode": 3,\n'
            '  "left_thumbnail_mode": 2,\n'
            '  "thumbnail_match_mode": 0,\n'
            '  "sort_mode": 1,\n'
            '  "items": [\n'
        )
        self.playlist_configs.png_file_match_rom_file = True
        playlist = RA_Playlist(self.playlist_configs)
        playlist.export_lpl_file(lpl_file_path)
        old_dir = LocalConfigs.export_to_directory
        LocalConfigs.export_to_directory = LocalConfigs.export_to_directory.joinpath(
            "retroarch"
        )
        playlist.export_boxarts()
        playlist.export_logos()
        playlist.export_snaps()
        playlist.export_titles()
        LocalConfigs.export_to_directory = old_dir

    def export_remap_file(self):
        if self.app_configs.rom is None or self.app_configs.remap is None:
            return

        src_file_path = WiiRA_Configs.repository_directory().joinpath(
            f"remaps\\{self.app_configs.remap}.rmp"
        )
        dst_file_path = LocalConfigs.export_to_directory.joinpath(
            f"{WiiRA_Configs.remaps_relative_directory}\\{self.app_configs.rom.file_title}.rmp"
        )
        if dst_file_path.exists() and dst_file_path.is_file():
            dst_file_path.unlink()
        Helper.copy_file_if_not_exist(src_file_path, dst_file_path)

    def export_all(self):
        app_dir = self.win_app_directory()
        if not Helper.verify_exist_directory_ex(app_dir):
            print(f"【错误】无效的目标文件夹 {app_dir}")
            return

        self.export_core_files()
        self.export_icon_png()
        self.export_meta_xml()
        self.export_cfg_file()
        self.export_playlist()
        self.export_remap_file()

    def create_forwarder_dol(self):
        src_file_path = LocalConfigs.repository_directory.joinpath(
            "wii\\wad\\public\\forwarder.dol"
        )

        plugin_name = WiiFlow_Configs.plugin_name.lower()
        app_folder_base_name_with_plugin_name = (
            f"{plugin_name}-{self.app_configs.app_folder_base_name}"
        )
        if plugin_name == self.app_configs.app_folder_base_name:
            app_folder_base_name_with_plugin_name = plugin_name

        root_dir = LocalConfigs.repository_directory.joinpath("wii\\wad")
        if Helper.files_in_letter_folder():
            letter = self.app_configs.app_name.upper()[0]
            if letter not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                letter = "#"
            root_dir = root_dir.joinpath(letter)

        dst_file_path = root_dir.joinpath(
            f"{self.app_configs.app_folder_base_name}\\res\\boot-{app_folder_base_name_with_plugin_name}.dol"
        )

        Helper.verify_exist_directory_ex(dst_file_path.parent)
        if dst_file_path.exists() and dst_file_path.is_file():
            return

        with open(src_file_path, "rb") as src, open(dst_file_path, "wb") as dst:
            head_bytes = 0x77426
            head = src.read(head_bytes)
            dst.write(head)

            path_list = [
                f"%s:/apps/{Platform.Wii_SD.drive}-{app_folder_base_name_with_plugin_name}/boot.dol",
                f"%s:/apps/{Platform.Wii_SD.drive}-{app_folder_base_name_with_plugin_name}-ss/boot.dol",
                f"%s:/apps/{Platform.Wii_USB.drive}-{app_folder_base_name_with_plugin_name}/boot.dol",
                f"%s:/apps/{Platform.Wii_USB.drive}-{app_folder_base_name_with_plugin_name}-ss/boot.dol",
            ]

            chunk_size_of_path_0 = 0x7752A - head_bytes
            written_bytes = dst.write(path_list[0].encode("ascii"))
            dst.write(b"\x00" * (chunk_size_of_path_0 - written_bytes))
            src.seek(chunk_size_of_path_0, 1)

            rb_mark = src.read(3)
            if rb_mark != b"rb\x00":
                return
            dst.write(rb_mark)

            chunk_size_of_path_1 = 0x77631 - 0x7752D
            written_bytes = dst.write(path_list[1].encode("ascii"))
            dst.write(b"\x00" * (chunk_size_of_path_1 - written_bytes))
            src.seek(chunk_size_of_path_1, 1)

            chunk_size_of_path_2 = 0x77735 - 0x77631
            written_bytes = dst.write(path_list[2].encode("ascii"))
            dst.write(b"\x00" * (chunk_size_of_path_2 - written_bytes))
            src.seek(chunk_size_of_path_2, 1)

            chunk_size_of_path_3 = 0x77E51 - 0x77735
            written_bytes = dst.write(path_list[3].encode("ascii"))
            dst.write(b"\x00" * (chunk_size_of_path_3 - written_bytes))
            src.seek(chunk_size_of_path_3, 1)

            dst.write(src.read())
