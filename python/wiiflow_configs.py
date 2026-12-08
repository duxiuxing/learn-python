# -- coding: UTF-8 --

import fnmatch
import re

from ra_configs import Platform
from ra_configs import RA_Configs
from ra_playlist_configs import RA_PlaylistConfigs
from rom import Rom
from wiiflow_game import WiiFlow_Game
from wiiflow_games_db import WiiFlow_GamesDB
from wiiflow_rom import WiiFlow_Rom
from wiiflow_roms_db import WiiFlow_RomsDB

class WiiFlow_Configs:
    plugin_name = None

    file_name_skip_regex = r"((dis[ck]|tape|side|track)[ _-]([b-l][^a-z]|0*[2-9]|0*[1-9][0-9]))|(^disc2[.]iso$)|(^neogeo[.]zip$)|(^funboot[.]rom$)|(^(ecs|exec|grom)[.]bin$)"

    @staticmethod
    def is_rom_file_name(file_name):
        if not fnmatch.fnmatch(file_name, f"*{RA_Configs.rom_file_extension}"):
            return False

        pattern = re.compile(WiiFlow_Configs.file_name_skip_regex)
        if pattern.match(file_name):
            return False
        else:
            return True

    website = None
    
    @staticmethod
    def create_playlist_configs(
        platform: Platform,
        rom_file_title_list: list | None = None,
    ) -> RA_PlaylistConfigs:
        game_list = []
        if rom_file_title_list is None:
            for rom in WiiFlow_RomsDB.all_roms():
                game_list.append(WiiFlow_GamesDB.query_game(game_id=rom.game_id))
        else:
            for rom_file_title in rom_file_title_list:
                rom = WiiFlow_RomsDB.query_rom(rom_file_title=rom_file_title)
                game_list.append(WiiFlow_GamesDB.query_game(game_id=rom.game_id))

        rom_list = []
        for game in sorted(game_list, key=lambda x: x.name):
            rom = WiiFlow_RomsDB.query_rom(game_id=game.id)
            rom_list.append(Rom(rom.file_name(), crc32=rom.crc32))

        return RA_PlaylistConfigs(rom_list, platform)
