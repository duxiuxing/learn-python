# -- coding: UTF-8 --

import re

from cps3_ra_playlist import cps3_rom_list
from game import Game
from games_db import GamesDB
from helper import Helper
from init_global_configs import Init_Global_Configs
from local_configs import LocalConfigs
from pathlib import Path
from rom import Rom
from roms_db import RomsDB
from wiiflow_configs import WiiFlow_Configs

# 生成 https://github.com/R-Sam-1980/cps3 里 fbn-roms 分支的 README.md
# 分支的 ROM 文件使用 cps3_ra_playlist.py 从 duxiuxing/cps3-db 分支拷贝过来
if __name__ == "__main__":
    Init_Global_Configs()

    fbn_rom_list = cps3_rom_list

    doc_path = LocalConfigs.export_to_directory.joinpath("README.md")
    if doc_path.exists() and doc_path.is_file():
        doc_path.unlink()

    with open(doc_path, "w", encoding="utf-8") as doc:
        doc.write(
            "# CPS-3 街机游戏 ROM 文件整理\n\n"
            "1G1R 是 one Game one ROM 的缩写，意思是一个游戏只选取一个最佳版本的 ROM 文件。\n\n"
            "下面表格里的 ROM 文件，是根据 FBNeo - Arcade Games.rdb 数据库里的描述，按照 1G1R 的策略筛选整理的，"
            "请优先使用 **Arcade (FinalBurn Neo)** 核心加载这些游戏：\n\n"
            "序号 | ROM 文件 | CRC32 | 游戏名称\n"
            "--- | --- | --- | ---\n"
        )

        index = 0
        for rom in sorted(fbn_rom_list, key=lambda x: x.file_name):
            rom = RomsDB.query_rom(rom_crc32=rom.crc32, rom_file_name=rom.file_name)
            game = GamesDB.query_game(game_id=rom.game_id)

            game_name = re.sub(r"\[.*?\]", "", game.zhcn_title[4:])
            # 在“J - 街头霸王3 三度冲击 - 未来战斗”后面加上“(宽屏版)”
            if rom.crc32 == "CF8E6FA9":
                game_name = game_name + "(宽屏版)"

            index = index + 1
            doc.write(f"{index} | {rom.file_name} | {rom.crc32} | {game_name}\n")
