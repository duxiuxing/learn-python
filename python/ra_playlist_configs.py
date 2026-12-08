# -- coding: UTF-8 --

from pathlib import Path
from ra_configs import Platform
from ra_configs import RA_Configs
from ra_playlist_item import LabelType
from rom import Rom


class RA_PlaylistConfigs:
    def __init__(self, rom_list: list[Rom], platform: Platform):
        self.rom_list = rom_list
        self.platform = platform

        """
        这个字段决定 RA_PlaylistItem.label 的取值
          LabelType.EN: 英文
          LabelType.ZHCN: 简体中文
        """
        self.item_label_type = LabelType.EN

        # 使用这个字段作为 RA_PlaylistItem.db_name
        self.item_db_name = RA_Configs.default_lpl_file_name

        # 如果不指定，则按照 v1.5 的格式输出 head
        self.head = None

        """
        控制 png 文件的命名方式
            False : 与 RA_PlaylistItem.label 匹配
            True : 默认与 RA_PlaylistItem.path 里 rom 文件匹配
        """
        if self.platform is Platform.PS3:
            self.png_file_match_rom_file = False
        else:
            self.png_file_match_rom_file = True

        # 如果不需要导出某种缩略图，可以把相应字段设为 None
        # 导出到 Named_Boxarts 文件夹
        if self.platform is Platform.Wii_SD or self.platform is Platform.Wii_USB:
            self.boxarts_folder = None
        else:
            self.boxarts_folder = "boxart"

        # 导出到 Named_Logos 文件夹
        if (
            self.platform is Platform.PS3
            or self.platform is Platform.Wii_SD
            or self.platform is Platform.Wii_USB
        ):
            self.logos_folder = None
        else:
            self.logos_folder = "logo"

        # 导出到 Named_Snaps 文件夹
        if self.platform is Platform.PS3:
            self.snaps_folder = "snap-ps3"
        else:
            self.snaps_folder = "snap"

        # 导出到 Named_Titles 文件夹
        self.titles_folder = "title"
