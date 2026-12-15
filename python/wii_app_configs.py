# -- coding: UTF-8 --

from helper import Helper
from local_configs import LocalConfigs
from ra_configs import Platform
from ra_configs import RA_Configs
from wiiflow_game import WiiFlow_Game
from wiiflow_games_db import WiiFlow_GamesDB
from wiiflow_rom import WiiFlow_Rom


class Wii_AppConfigs:
    default_short_description = None

    def __init__(
        self,
        app_name: str,
        app_folder_base_name: str,
        rom: WiiFlow_Rom | None,
        remap: str | None = None,
    ):
        # meta.xml 使用这个字段作为 App 的名字
        self.app_name = app_name

        # 根据这个字段在 apps 文件夹里创建 App 文件夹
        self.app_folder_base_name = app_folder_base_name

        # App 自启动的 ROM
        self.rom = rom

        # App 使用的按键映射
        self.remap = remap

        # 只支持 Platform.Wii_SD 或者 Platform.Wii_USB
        self.platform = Platform.Wii_SD

        # App 使用的 .cfg 文件名
        self.cfg_file_name = None

        # meta.xml 使用这个字段作为 App 的短描述
        self.short_description = Wii_AppConfigs.default_short_description

        # meta.xml 使用这个字段作为 App 的详细描述
        self.long_description = None
        if rom is not None:
            game = WiiFlow_GamesDB.query_game(game_id=rom.game_id)
            game_name = game.name.replace("&", "&amp;")
            if game.developer == game.publisher:
                self.long_description = (
                    f"{game_name}\n\n"
                    f"- Developer &amp; Publisher: {game.developer}\n"
                    f"- Genre: {game.en_genre}\n"
                    f"- Release Date: {game.date}\n"
                    f"- Max Players: {game.players}"
                )
            else:
                self.long_description = (
                    f"{game_name}\n\n"
                    f"- Developer: {game.developer}\n"
                    f"- Publisher: {game.publisher}\n"
                    f"- Genre: {game.en_genre}\n"
                    f"- Release Date: {game.date}\n"
                    f"- Max Players: {game.players}"
                )

        """
        - 对于自启动 ROM 的 App，老版本的核心在游戏关闭之后不会自动退出 App，
          这种 App 需要把 use_favorites_as_playlist 设置为 True；
        
        - 如果核心支持的游戏数量不多（比如 CPS3），把 use_favorites_as_playlist 设置为 True 后，
          App 会隐藏 Playlist 菜单，并把所有游戏都加入到收藏列表，这样界面更简洁
        """
        self.use_favorites_as_playlist = False

    def wii_roms_directory(self):
        return f"{self.platform.drive}:/{RA_Configs.roms_relative_directory[self.platform]}".replace(
            "\\", "/"
        )

    def res_directory(self):
        root_dir = LocalConfigs.repository_directory.joinpath(
            "wii\\apps",
        )
        if Helper.files_in_letter_folder():
            letter = self.app_name.upper()[0]
            if letter not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                letter = "#"
            root_dir = root_dir.joinpath(letter)

        return root_dir.joinpath(self.app_folder_base_name)
