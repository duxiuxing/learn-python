# -- coding: UTF-8 --

import os
import re

from init_global_configs import Init_Global_Configs
from local_configs import LocalConfigs
from pathlib import Path
from ra_configs import Platform
from ra_configs import RA_Configs
from wii_ra_configs import WiiRA_Configs
from wiiflow_configs import WiiFlow_Configs
from wiiflow_game import WiiFlow_Game
from wiiflow_games_db import WiiFlow_GamesDB
from wiiflow_rom import WiiFlow_Rom
from wiiflow_roms_db import WiiFlow_RomsDB

# 生成 https://github.com/R-Sam-1980/cps3 里 wii-roms 分支的 README.md
# 分支的 ROM 文件使用 cps3_ra_playlist.py 从 duxiuxing/cps3-db 分支拷贝过来
if __name__ == "__main__":
    Init_Global_Configs()

    doc_path = LocalConfigs.export_to_directory.joinpath("README.md")
    if doc_path.exists() and doc_path.is_file():
        doc_path.unlink()

    with open(doc_path, "w", encoding="utf-8") as doc:
        doc.write(
            "# Wii 端 CPS-3 街机游戏 ROM 文件整理\n\n"
            "1G1R 是 one Game one ROM 的缩写，意思是一个游戏只选取一个最佳版本的 ROM 文件。\n\n"
            "下面表格里的 ROM 文件，是按照 1G1R 的策略筛选整理的，"
            f"请使用 **{WiiRA_Configs.core_name}** 核心加载这些游戏：\n\n"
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
            "\n虽然 Wii 端最新版的 RetroArch 存在较明显的兼容性和稳定性问题，但是对比测试表明，"
            f"如果选择 1.22.2 版本的核心文件 {WiiRA_Configs.core_file_name} 来加载以上的 ROM 文件，游戏流畅度会有明显改善。\n\n"
            f"首次加载 ROM 文件的时候，{WiiRA_Configs.core_name} 核心需要额外耗时，在 SD 卡的 retroarch/system/cache 目录里生成缓存文件，"
            "所有缓存文件的总大小约 460 MB。缓存文件生成完毕之后，后续每次加载游戏的耗时都会显著缩短。\n\n"
            "Wii 虽比 CPS-3 基板晚面世近 10 年，但受限于主机机能和模拟器当前的优化程度，仍无法做到“完美运行”。"
            "Wii 端的 RetroArch 可以借助跳帧（Frameskip）换取游戏流畅度，"
            "因此，如果只是想尝鲜，Wii 是可行的选择，但如果追求完整体验，建议还是选择性能更强的设备吧。\n"
        )
