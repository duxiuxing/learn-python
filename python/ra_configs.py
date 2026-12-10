# -- coding: UTF-8 --

from enum import Enum
from local_configs import LocalConfigs
from pathlib import Path


class Platform(Enum):
    Android = 1
    iPadOS = 2
    PS3 = 3
    tvOS = 4
    Wii_SD = (5, "sd")
    Wii_USB = (6, "usb")
    WiiU = 7
    Windows = 8
    XBOX = 9

    def __init__(self, index: int, drive: str = ""):
        self.index = index
        self.drive = drive


class RA_Configs:
    rom_file_extension = ".zip"
    rom_file_renameable = False

    default_lpl_file_name = None

    roms_relative_directory = {}

    @staticmethod
    def set_roms_relative_directory(dir, platform: Platform | None = None):
        if platform is None:
            for platform in Platform:
                RA_Configs.roms_relative_directory[platform] = dir
        else:
            RA_Configs.roms_relative_directory[platform] = dir
