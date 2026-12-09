# -- coding: UTF-8 --

import os
import re

from game import Game
from games_db import GamesDB
from init_global_configs import Init_Global_Configs
from local_configs import LocalConfigs
from pathlib import Path
from ra_configs import Platform
from ra_configs import RA_Configs
from rom import Rom
from roms_db import RomsDB
from wii_ra_configs import WiiRA_Configs
from wii_ss_configs import WiiSS_Configs
from wiiflow_configs import WiiFlow_Configs
from wiiflow_game import WiiFlow_Game
from wiiflow_games_db import WiiFlow_GamesDB
from wiiflow_rom import WiiFlow_Rom
from wiiflow_roms_db import WiiFlow_RomsDB

# 生成 https://github.com/R-Sam-1980/cps1 里 wii-roms 分支的 README.md
# 分支的 ROM 文件使用 cps1_ra_playlist.py 从 duxiuxing/cps1-db 分支拷贝过来
if __name__ == "__main__":
    Init_Global_Configs()

    doc_path = LocalConfigs.export_to_directory.joinpath("README.md")
    if doc_path.exists() and doc_path.is_file():
        doc_path.unlink()

    with open(doc_path, "w", encoding="utf-8") as doc:
        doc.write(
            "# Wii 端 CPS-1 街机游戏 ROM 文件整理\n\n\n"
            f"## {WiiRA_Configs.core_name} 核心支持的游戏列表\n\n"
            "1G1R 是 one Game one ROM 的缩写，意思是一个游戏只选取一个最佳版本的 ROM 文件。\n\n"
            "下面表格里的 ROM 文件，是按照 1G1R 的策略筛选整理的：\n\n"
            "序号 | ROM 文件 | CRC32 | 英文名 | 中文名\n"
            "--- | --- | --- | --- | ---\n"
        )

        roms_dir = LocalConfigs.export_to_directory.joinpath(
            RA_Configs.roms_relative_directory[Platform.Wii_SD]
        )
        index = 0
        for rom_file_name in os.listdir(roms_dir):
            if not WiiFlow_Configs.is_rom_file_name(rom_file_name):
                continue

            index = index + 1
            rom = WiiFlow_RomsDB.query_rom(rom_file_title=Path(rom_file_name).stem)
            game = WiiFlow_GamesDB.query_game(game_id=rom.game_id)
            clean_zhcn_title = re.sub(r"\[.*?\]", "", game.zhcn_title[4:])
            doc.write(
                f"{index} | {rom_file_name} | {rom.crc32} | {game.en_title} | {clean_zhcn_title}\n"
            )

        doc.write(
            "\nWii 端最新版的 RetroArch 存在较明显的兼容性和稳定性问题，测试表明，最新 1.22.2 版本的核心文件"
            f" {WiiRA_Configs.core_file_name} 在访问 USB 设备的时候经常出错，频繁读写存档会造成程序崩溃甚至死机。"
            f"因此大部分情况下，更推荐使用 **SS‑Hexaeco** 里的核心文件 {WiiSS_Configs.core_file_name} 来加载以上的 ROM 文件。\n\n"
            "> **SS‑Hexaeco**（又称 RA‑Hexaeco），其中 SS = SuperrSonic，是这个改版作者的网名，Hexaeco 是项目名。"
            "它是专门给破解 Wii 主机定制的 RetroArch 民间改版，是 Wii 复古模拟器圈很有名的整合包。\n\n\n"
        )

        doc.write(
            f"## {WiiRA_Configs.core_name} 核心不支持的游戏列表\n\n"
            "序号 | ROM 文件 | 英文名 | 中文名 | 问题描述\n"
            "--- | --- | --- | --- | ---\n"
        )

        rom_file_name_to_bug_dict = {
            "cawing.zip": "第1关从云层下降到海面不久，后方出<br>现的敌机会呈现黑色，游戏随后卡死",
            "forgottn.zip": "部分按键无效",
        }
        index = 0
        for rom_file_name, bug in rom_file_name_to_bug_dict.items():
            index = index + 1
            rom = RomsDB.query_rom(rom_file_name=rom_file_name)
            game = GamesDB.query_game(game_id=rom.game_id)
            doc.write(
                f"{index} | {rom_file_name} | {game.en_title} | {game.zhcn_title[4:]} | {bug}\n"
            )
