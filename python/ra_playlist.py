# -- coding: UTF-8 --

from game import Game
from games_db import GamesDB
from helper import Helper
from local_configs import LocalConfigs
from pathlib import Path
from PIL import Image
from ra_configs import Platform
from ra_configs import RA_Configs
from ra_playlist_configs import RA_PlaylistConfigs
from ra_playlist_item import LabelType
from ra_playlist_item import RA_PlaylistItem
from resource_file_helper import ResourceFileHelper
from rom import Rom
from roms_db import RomsDB


class RA_Playlist:
    def __init__(self, configs: RA_PlaylistConfigs):
        self.configs = configs
        self.item_list = None

    def full_item_path(self, rom_file_name) -> str:
        rom_relative_path = f"{RA_Configs.roms_relative_directory[self.configs.platform]}\\{rom_file_name}"

        if self.configs.platform is Platform.Android:
            return f"/storage/emulated/0/{rom_relative_path}".replace("\\", "/")
        elif self.configs.platform is Platform.iPadOS:
            return f"~/Documents/RetroArch/{rom_relative_path}".replace("\\", "/")
        elif self.configs.platform is Platform.PS3:
            return f"/dev_hdd0/game/RETROARCH/USRDIR/{rom_relative_path}".replace(
                "\\", "/"
            )
        elif self.configs.platform is Platform.tvOS:
            return f"~/Library/Caches/RetroArch/{rom_relative_path}".replace("\\", "/")
        elif self.configs.platform is Platform.Wii_SD:
            return f"{Platform.Wii_SD.drive}:/{rom_relative_path}".replace("\\", "/")
        elif self.configs.platform is Platform.Wii_USB:
            return f"{Platform.Wii_USB.drive}:/{rom_relative_path}".replace("\\", "/")
        elif self.configs.platform is Platform.WiiU:
            return None
        elif self.configs.platform is Platform.Windows:
            return f"X:\\{rom_relative_path}".replace("\\", "\\\\")
        elif self.configs.platform is Platform.XBOX:
            return f"E:\\{rom_relative_path}".replace("\\", "\\\\")

    def get_head(self):
        """
        如果不指定，则按照 v1.5 的格式输出 head
            - sort_mode = 1 时，表示按照音序排序
            - sort_mode = 2 时，表示不排序

        潜规则：
            1. LabelType.EN.value 刚好是 1，LabelType.ZHCN.value 刚好是 2
            2. configs.rom_list 已经按照汉语拼音做好排序
        """
        if self.configs.head is None:
            return (
                "{\n"
                '  "version": "1.5",\n'
                '  "default_core_path": "DETECT",\n'
                '  "default_core_name": "DETECT",\n'
                '  "label_display_mode": 0,\n'
                '  "right_thumbnail_mode": 4,\n'
                '  "left_thumbnail_mode": 2,\n'
                '  "thumbnail_match_mode": 0,\n'
                f'  "sort_mode": {self.configs.item_label_type.value},\n'
                '  "items": [\n'
            )
        else:
            return self.configs.head

    def get_item_list(self):
        if self.item_list is None:
            item_list = []
            for rom_item in self.configs.rom_list:
                rom = RomsDB.query_rom(
                    rom_crc32=rom_item.crc32, rom_file_name=rom_item.file_name
                )
                game = GamesDB.query_game(game_id=rom.game_id)
                label_str = game.en_title
                if self.configs.item_label_type is LabelType.ZHCN:
                    label_str = game.zhcn_title
                if label_str is None:
                    label_str = game.en_title

                item = RA_PlaylistItem(
                    path=self.full_item_path(rom.file_name),
                    label=label_str,
                    crc32=rom.crc32,
                    db_name=self.configs.item_db_name,
                )
                item_list.append(item)

            # init_global_configs.py 里的 rom_list 是按照中文做好排序的
            if self.configs.item_label_type is LabelType.EN:
                # 如果输出是英文，则需要重新根据英文名称排序
                self.item_list = sorted(item_list, key=lambda x: x.label)
            else:
                self.item_list = item_list
        return self.item_list

    @staticmethod
    def export_rom_file(rom: Rom, dst_dir: Path, dst_file_name: str | None):
        if rom is None:
            return

        src_file_path = ResourceFileHelper.compute_rom_file_path(rom, True)
        if not src_file_path.exists():
            src_file_path = ResourceFileHelper.compute_rom_file_path(rom, False)

        if not src_file_path.exists():
            print(f"【错误】无效的源文件 {src_file_path}")
            return

        if dst_file_name is None:
            Helper.copy_file_to_directory(src_file_path, dst_dir)
        elif RA_Configs.rom_file_renameable:
            dst_file_path = dst_dir.joinpath(dst_file_name)
            Helper.copy_file_if_not_exist(src_file_path, dst_file_path)
        else:
            if src_file_path.name != dst_file_name:
                print(
                    f"【错误】{src_file_path.name} 与 lpl 里的文件名 {dst_file_name} 不匹配"
                )
            Helper.copy_file_to_directory(src_file_path, dst_dir)

    def export_rom_files(self, dst_dir):
        for item in self.get_item_list():
            rom = RomsDB.query_rom(rom_crc32=item.crc32)
            RA_Playlist.export_rom_file(rom, dst_dir, Path(item.path).name)
            RA_Playlist.export_rom_file(rom.parent_rom, dst_dir, None)

    def export_lpl_file(self, lpl_file_path: Path | None = None):
        if lpl_file_path is None:
            lpl_file_path = LocalConfigs.export_to_directory.joinpath(
                f"playlists\\{self.configs.item_db_name}",
            )
        if not Helper.verify_exist_directory_ex(lpl_file_path.parent):
            print(f"【错误】无效的目标文件 {lpl_file_path}")
            return
        if lpl_file_path.exists() and lpl_file_path.is_file():
            lpl_file_path.unlink()

        with open(lpl_file_path, "w", encoding="utf-8") as lpl_file:
            lpl_file.write(self.get_head())

            first_item = True
            for item in self.get_item_list():
                if first_item:
                    first_item = False
                    lpl_file.write("    {\n")
                else:
                    lpl_file.write(",\n    {\n")

                lpl_file.write(f'      "path": "{item.path}",\n')
                lpl_file.write(f'      "label": "{item.label}",\n')
                lpl_file.write('      "core_path": "DETECT",\n')
                lpl_file.write('      "core_name": "DETECT",\n')
                lpl_file.write(f'      "crc32": "{item.crc32}|crc",\n')
                lpl_file.write(f'      "db_name": "{item.db_name}"\n')
                lpl_file.write("    }")

            lpl_file.write("\n  ]\n}\n")

    def export_thumbnails_png(self, src_folder_name, dst_folder_name):
        if src_folder_name is None:
            return

        dst_dir = LocalConfigs.export_to_directory.joinpath(
            f"thumbnails\\{self.configs.item_db_name.stem}\\{dst_folder_name}",
        )
        for item in self.get_item_list():
            rom = RomsDB.query_rom(rom_crc32=item.crc32)
            src_file_path = ResourceFileHelper.compute_rom_media_file_path(
                rom, src_folder_name, ".png"
            )
            dst_file_name = f"{rom.file_title()}.png"
            if not self.configs.png_file_match_rom_file:
                dst_file_name = f"{item.label}.png"
            dst_file_path = dst_dir.joinpath(dst_file_name)
            Helper.copy_file_if_not_exist(src_file_path, dst_file_path)

    def export_boxarts(self):
        self.export_thumbnails_png(self.configs.boxarts_folder, "Named_Boxarts")

    def export_logos(self):
        self.export_thumbnails_png(self.configs.logos_folder, "Named_Logos")

    def export_snaps(self):
        self.export_thumbnails_png(self.configs.snaps_folder, "Named_Snaps")

    def export_titles(self):
        self.export_thumbnails_png(self.configs.titles_folder, "Named_Titles")

    def export_thumbnails(self):
        self.export_boxarts()
        self.export_logos()
        self.export_snaps()
        self.export_titles()
