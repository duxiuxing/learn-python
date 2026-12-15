# -- coding: UTF-8 --

from enum import Enum, auto
from game import Game
from games_db import GamesDB
from helper import Helper
from local_configs import LocalConfigs
from logo import Logo
from pathlib import Path
from PIL import Image
from resource_file_helper import ResourceFileHelper
from wii_standard_channel import (
    S_BANNER_WIDTH,
    S_BANNER_HEIGHT,
    S_ICON_WIDTH,
    S_ICON_HEIGHT,
)
from wiiflow_rom import WiiFlow_Rom
from wiiflow_roms_db import WiiFlow_RomsDB

W_BANNER_WIDTH = 810
W_BANNER_HEIGHT = S_BANNER_HEIGHT

W_ICON_WIDTH = 176
W_ICON_HEIGHT = S_ICON_HEIGHT


class WBannerAlign(Enum):
    Blank = auto()

    LeftTop = auto()
    LeftBottom = auto()

    RightTop = auto()
    RightBottom = auto()

    TopCenter = auto()
    BottomCenter = auto()

    Custom = auto()


class WBannerSmallLogoConfigs:
    def __init__(self):
        self.align = WBannerAlign.Blank
        self.file_path = None


class WBannerSmallLogo:
    def __init__(self, configs: WBannerSmallLogoConfigs):
        self.configs = configs
        self.image = Image.open(self.configs.file_path)

    def offset_x_top(self):
        return 39

    def offset_x_bottom(self):
        return 10

    def offset_y(self):
        return 8

    def left_top(self) -> tuple | None:
        if self.configs.align is WBannerAlign.LeftTop:
            return (self.offset_x_top(), self.offset_y())
        elif self.configs.align is WBannerAlign.LeftBottom:
            return (
                self.offset_x_bottom(),
                W_BANNER_HEIGHT - self.offset_y() - self.image.height,
            )
        elif self.configs.align is WBannerAlign.RightTop:
            return (
                W_BANNER_WIDTH - self.offset_x_top() - self.image.width,
                self.offset_y(),
            )
        elif self.configs.align is WBannerAlign.RightBottom:
            return (
                W_BANNER_WIDTH - self.offset_x_bottom() - self.image.width,
                W_BANNER_HEIGHT - self.offset_y() - self.image.height,
            )
        elif self.configs.align is WBannerAlign.TopCenter:
            return (int((W_BANNER_WIDTH - self.image.width) / 2), self.offset_y())
        elif self.configs.align is WBannerAlign.BottomCenter:
            return (
                int((W_BANNER_WIDTH - self.image.width) / 2),
                W_BANNER_HEIGHT - self.offset_y() - self.image.height,
            )
        else:
            return None

    def paste_to(self, banner: Image):
        if self.configs.align is WBannerAlign.Blank:
            return
        banner.paste(self.image, self.left_top(), mask=self.image)


class WBannerBigLogoConfigs:
    def __init__(self):
        self.size = None
        self.align = WBannerAlign.Blank
        self.custom_left_top = None
        self.file_path = None


class WBannerBigLogo:
    def __init__(self, configs: WBannerBigLogoConfigs):
        self.configs = configs
        self.image = None

    def offset_x_top(self):
        return 34

    def offset_x_bottom(self):
        return 6

    def offset_y(self):
        return 8

    def get_left_top(self) -> tuple | None:
        if self.configs.align is WBannerAlign.LeftTop:
            return (self.offset_x_top(), self.offset_y())
        elif self.configs.align is WBannerAlign.LeftBottom:
            return (
                self.offset_x_bottom(),
                W_BANNER_HEIGHT - self.offset_y() - self.image.height,
            )
        elif self.configs.align is WBannerAlign.RightTop:
            return (
                W_BANNER_WIDTH - self.offset_x_top() - self.image.width,
                self.offset_y(),
            )
        elif self.configs.align is WBannerAlign.RightBottom:
            return (
                W_BANNER_WIDTH - self.offset_x_bottom() - self.image.width,
                W_BANNER_HEIGHT - self.offset_y() - self.image.height,
            )
        elif self.configs.align is WBannerAlign.TopCenter:
            return (int((W_BANNER_WIDTH - self.image.width) / 2), self.offset_y())
        elif self.configs.align is WBannerAlign.BottomCenter:
            return (
                int((W_BANNER_WIDTH - self.image.width) / 2),
                W_BANNER_HEIGHT - self.offset_y() - self.image.height,
            )
        elif self.configs.align is WBannerAlign.Custom:
            return self.configs.custom_left_top
        else:
            return None

    def paste_to(self, banner: Image):
        if self.configs.align is WBannerAlign.Blank:
            return

        self.image = Image.open(self.configs.file_path).resize(self.configs.size)
        banner.paste(self.image, self.get_left_top(), mask=self.image)


class WChannelConfigs:
    icon_png_name = "IconImage.png"

    def __init__(self, rom_file_title, index=None):
        self.rom_file_title = rom_file_title
        self.index = index

        self.small_logo_configs = WBannerSmallLogoConfigs()
        logo_path = self.res_directory().joinpath("small-logo.png")
        if not logo_path.exists():
            logo_path = LocalConfigs.repository_directory.joinpath(
                "wii\\wad\\public\\small-logo.png"
            )
        self.small_logo_configs.file_path = logo_path

        self.big_logo_configs = WBannerBigLogoConfigs()
        logo_path = self.res_directory().joinpath("big-logo.png")
        if not logo_path.exists():
            rom = WiiFlow_RomsDB.query_rom(rom_file_title=self.rom_file_title)
            game = GamesDB.query_game(game_id=rom.game_id)
            logo_path = ResourceFileHelper.compute_game_media_file_path(
                game, "logo", ".png"
            )
        self.big_logo_configs.file_path = logo_path

    def res_directory(self):
        root_dir = LocalConfigs.repository_directory.joinpath(
            "wii\\wad",
        )
        if Helper.files_in_letter_folder():
            rom = WiiFlow_RomsDB.query_rom(rom_file_title=self.rom_file_title)
            game = GamesDB.query_game(game_id=rom.game_id)
            letter = game.en_title.upper()[0]
            if letter not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                letter = "#"
            root_dir = root_dir.joinpath(letter)

        root_dir = root_dir.joinpath(self.rom_file_title)
        if self.index is None:
            return root_dir.joinpath("w")
        else:
            return root_dir.joinpath(f"w{self.index}")


class WChannel:
    configs_list = []

    @staticmethod
    def add_configs(configs: WChannelConfigs):
        WChannel.configs_list.append(configs)

    @staticmethod
    def create_pngs(rom_file_title_filter=None):
        for configs in WChannel.configs_list:
            if rom_file_title_filter is None:
                channel = WChannel(configs)
                channel.create_banner_png()
                channel.create_icon_png()
            elif rom_file_title_filter == configs.rom_file_title:
                channel = WChannel(configs)
                channel.create_banner_png()
                channel.create_icon_png()

    def __init__(self, configs: WChannelConfigs):
        self.configs = configs

    def load_banner_bg(self):
        file_path = self.configs.res_directory().joinpath(
            "banner-bg.png",
        )
        if file_path.exists() and file_path.is_file():
            return Image.open(file_path)
        else:
            rom = WiiFlow_RomsDB.query_rom(rom_file_title=self.configs.rom_file_title)
            game = GamesDB.query_game(game_id=rom.game_id)
            marquee_path = ResourceFileHelper.compute_game_media_file_path(
                game, "marquee", ".jpg"
            )
            if marquee_path.exists() and marquee_path.is_file():
                image = Image.open(marquee_path).resize(
                    (
                        W_BANNER_WIDTH,
                        W_BANNER_HEIGHT,
                    )
                )
                Helper.verify_exist_directory_ex(file_path.parent)
                image.save(file_path, format="PNG")
                return image
            else:
                print(f"【错误】无效的源文件 {marquee_path}")
                return None

    def create_banner_png(self):
        banner = self.load_banner_bg()
        if banner is None:
            return
        if banner.width != W_BANNER_WIDTH or banner.height != W_BANNER_HEIGHT:
            print(
                "【错误】banner-bg.png 不符合宽高要求\n"
                f"{banner.width} x {banner.height}：{self.configs.res_directory()}"
            )
            return

        WBannerSmallLogo(self.configs.small_logo_configs).paste_to(banner)
        WBannerBigLogo(self.configs.big_logo_configs).paste_to(banner)

        file_path = self.configs.res_directory().joinpath("banner-preview.png")
        if file_path.exists() and file_path.is_file():
            file_path.unlink()
        banner.save(file_path)

        file_path = self.configs.res_directory().joinpath("MenuScreen1.png")
        if file_path.exists() and file_path.is_file():
            file_path.unlink()
        banner.resize(
            (
                S_BANNER_WIDTH,
                S_BANNER_HEIGHT,
            )
        ).save(file_path)

    def load_icon_bg(self):
        file_path = self.configs.res_directory().joinpath("icon-bg.png")
        if file_path.exists() and file_path.is_file():
            return Image.open(file_path)
        else:
            print(f"【错误】无效的源文件 {file_path}")
            return None

    def create_icon_png(self):
        icon = self.load_icon_bg()
        if icon is None:
            return
        if icon.width != W_ICON_WIDTH or icon.height != W_ICON_HEIGHT:
            print(
                "【错误】icon-bg.png 不符合宽高要求\n"
                f"{icon.width} x {icon.height}：{self.configs.res_directory()}"
            )
            return

        logo_path = self.configs.res_directory().joinpath("icon.png")
        if not logo_path.exists():
            logo_path = self.configs.big_logo_configs.file_path
        logo = Logo.resize(
            logo_path,
            max_width=150,
            max_height=80,
            min_height=62,
        )
        x_offset = int((icon.width - logo.width) / 2)
        y_offset = int((icon.height - logo.height) / 2)
        icon.paste(logo, (x_offset, y_offset), mask=logo)

        file_path = self.configs.res_directory().joinpath("icon-preview.png")
        if file_path.exists() and file_path.is_file():
            file_path.unlink()
        icon.save(file_path)

        file_path = self.configs.res_directory().joinpath(WChannelConfigs.icon_png_name)
        if file_path.exists() and file_path.is_file():
            file_path.unlink()
        icon.resize(
            (
                S_ICON_WIDTH,
                S_ICON_HEIGHT,
            )
        ).save(file_path)
