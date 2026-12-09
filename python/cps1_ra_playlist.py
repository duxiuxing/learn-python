# -- coding: UTF-8 --

from game import Game
from games_db import GamesDB
from init_global_configs import Init_Global_Configs
from local_configs import LocalConfigs
from pathlib import Path
from ra_configs import Platform
from ra_configs import RA_Configs
from ra_playlist import RA_Playlist
from ra_playlist_configs import RA_PlaylistConfigs
from ra_playlist_item import LabelType
from ra_playlist_item import RA_PlaylistItem
from rom import Rom
from roms_db import RomsDB
from wiiflow_configs import WiiFlow_Configs

# 按照中文名的音序排列
cps1_rom_list = [
    # # - 1941 反击战
    Rom("1941.zip"),
    # C - 出击飞龙
    Rom("striderj.zip"),
    # C - 惩罚者
    Rom("punisher.zip"),
    # C - 雌虎战机
    Rom("cawing.zip"),
    # D - 大魔界村
    Rom("ghouls.zip"),
    # J - 街头霸王2 四大天王
    Rom("sf2ce.zip"),
    # J - 街头霸王2 天下斗士
    Rom("sf2.zip"),
    # J - 街头霸王2 战斗宣言
    Rom("sf2hf.zip"),
    # K - 快打旋风
    Rom("ffight.zip"),
    # K - 恐龙快打
    Rom("dino.zip"),
    # L - 洛克人 力量之战(CPS-1版)
    Rom("megaman.zip"),
    # L - 龙之迷题
    Rom("qad.zip"),
    # L - 龙王战士
    Rom("kod.zip"),
    # M - 冒险问答 卡普空世界2
    Rom("cworld2j.zip"),
    # M - 名将
    Rom("captcomm.zip"),
    # M - 梦幻冒险
    Rom("nemo.zip"),
    # M - 魔法剑 英雄的幻想
    Rom("msword.zip"),
    # M - 魔法方块
    Rom("pnickj.zip"),
    # M - 魔鬼气泡3
    Rom("pang3.zip"),
    # Q - 奇迹三世界
    Rom("3wonders.zip"),
    # S - 双麒儿
    Rom("mtwins.zip"),
    # S - 失落的世界
    Rom("forgottn.zip"),
    # S - 少年街霸(CPS-1版)
    Rom("sfzch.zip"),
    # S - 摔角霸王[1]
    Rom("slammast.zip"),
    # S - 摔角霸王[1 Duo] 最终之战
    Rom("mbombrd.zip"),
    # T - 吞食天地[1] 王朝战争
    Rom("dynwar.zip"),
    # T - 吞食天地[2] 赤壁之战
    Rom("wof.zip"),
    # W - 威洛之旅
    Rom("willow.zip", crc32="890E3C76"),
    # W - 威虎战机 雷暴行动
    Rom("varth.zip"),
    # W - 问答 信长之野望2
    Rom("qtono2j.zip"),
    # Y - 圆桌骑士
    Rom("knights.zip"),
    # Z - 战区88
    Rom("unsquad.zip"),
    # Z - 战场之狼2
    Rom("mercs.zip"),
]

if __name__ == "__main__":
    Init_Global_Configs()

    fbn_rom_list = cps1_rom_list
    configs = None
    label_type = LabelType.ZHCN

    while True:
        export_to_dir = LocalConfigs.export_to_directory
        print(
            f"\n即将导出列表和缩略图到目标文件夹\n默认目标文件夹路径：{export_to_dir}"
        )
        user_input = input("请确认目标文件夹路径，使用默认路径请直接按回车 > ")
        if len(user_input) > 0:
            export_to_dir = Path(user_input)

        if export_to_dir.exists() and export_to_dir.is_dir():
            LocalConfigs.export_to_directory = export_to_dir
        else:
            print(f"【错误】无效的文件夹路径：{export_to_dir}")
            continue

        platform_list_str = "\n"
        for platform in Platform:
            platform_list_str = (
                platform_list_str + f"{platform.index}. {platform.name}\n"
            )

        print(f"{platform_list_str}其他输入表示退出")
        user_input = input("请选择 RetroArch 运行的平台，输入对应的序号 > ")
        try:
            platform_index = int(user_input)
            if platform_index == Platform.Android.index:
                configs = RA_PlaylistConfigs(fbn_rom_list, Platform.Android)
                break
            elif platform_index == Platform.iPadOS.index:
                configs = RA_PlaylistConfigs(fbn_rom_list, Platform.iPadOS)
                break
            elif platform_index == Platform.PS3.index:
                configs = RA_PlaylistConfigs(fbn_rom_list, Platform.PS3)
                break
            elif platform_index == Platform.tvOS.index:
                configs = RA_PlaylistConfigs(fbn_rom_list, Platform.tvOS)
                break
            elif platform_index == Platform.Wii_SD.index:
                configs = WiiFlow_Configs.create_playlist_configs(Platform.Wii_SD)
                label_type = LabelType.EN
                break
            elif platform_index == Platform.Wii_USB.index:
                configs = WiiFlow_Configs.create_playlist_configs(Platform.Wii_USB)
                label_type = LabelType.EN
                break
            elif platform_index == Platform.WiiU.index:
                configs = RA_PlaylistConfigs(fbn_rom_list, Platform.WiiU)
                break
            elif platform_index == Platform.Windows.index:
                configs = RA_PlaylistConfigs(fbn_rom_list, Platform.Windows)
                break
            elif platform_index == Platform.XBOX.index:
                configs = RA_PlaylistConfigs(fbn_rom_list, Platform.XBOX)
                break
            else:
                exit()
        except ValueError:
            exit()

    lpl_to_boxarts_folder = {}
    lpl_to_logos_folder = {}

    lpl_file_name = RA_Configs.default_lpl_file_name
    lpl_to_boxarts_folder[lpl_file_name] = "boxart"
    lpl_to_logos_folder[lpl_file_name] = "logo"

    lpl_file_name = Path("Ring - CP System I.lpl")
    lpl_to_boxarts_folder[lpl_file_name] = "boxart-ring"
    lpl_to_logos_folder[lpl_file_name] = "logo-ring"

    lpl_file_name = Path("Stuartc49 - CP System I.lpl")
    lpl_to_boxarts_folder[lpl_file_name] = "boxart-stuartc49"
    lpl_to_logos_folder[lpl_file_name] = "logo"

    while configs is not None:
        configs.item_label_type = label_type
        index_to_lpl_file_name = {}
        index = 0
        for lpl_file_name in lpl_to_boxarts_folder.keys():
            index = index + 1
            index_to_lpl_file_name[index] = lpl_file_name

        lpl_file_name_list = "\n"
        for index, lpl_file_name in index_to_lpl_file_name.items():
            lpl_file_name_list = lpl_file_name_list + f"{index}. {lpl_file_name}\n"

        print(f"{lpl_file_name_list}其他输入表示退出")
        user_input = input("请选择游戏列表，输入对应的序号 > ")
        try:
            index = int(user_input)
            lpl_file_name = index_to_lpl_file_name.get(index)
            if lpl_file_name is None:
                exit()
            else:
                if lpl_file_name == Path("Ring - CP System I.lpl"):
                    new_rom_list = []
                    rom_file_name_list = ["qad.zip", "cworld2j.zip", "qtono2j.zip"]
                    for rom in configs.rom_list:
                        if rom.file_name in rom_file_name_list:
                            continue
                        else:
                            new_rom_list.append(rom)
                    configs.rom_list = new_rom_list

                configs.item_db_name = lpl_file_name

                if (
                    configs.platform is Platform.Wii_SD
                    or configs.platform is Platform.Wii_USB
                ):
                    configs.boxarts_folder = None
                else:
                    configs.boxarts_folder = lpl_to_boxarts_folder[lpl_file_name]

                if (
                    configs.platform is Platform.PS3
                    or configs.platform is Platform.Wii_SD
                    or configs.platform is Platform.Wii_USB
                ):
                    configs.logos_folder = None
                else:
                    configs.logos_folder = lpl_to_logos_folder[lpl_file_name]
        except ValueError:
            exit()

        while True:
            print(
                "\n1. 导出 ROM 文件\n"
                f"2. 导出列表文件 {configs.item_db_name}\n"
                "3. 导出 Boxarts 文件\n"
                "4. 导出 Logos 文件\n"
                "5. 导出 Snaps 文件\n"
                "6. 导出 Titles 文件\n"
                "7. 导出所有图片文件\n"
                "8. 重新选择游戏列表\n"
                "其他输入表示退出"
            )
            user_input = input("请输入操作的序号 > ")
            try:
                number = int(user_input)
                playlist = RA_Playlist(configs)

                if number == 1:
                    roms_dir = LocalConfigs.export_to_directory.joinpath(
                        RA_Configs.roms_relative_directory[configs.platform]
                    )
                    playlist.export_rom_files(roms_dir)
                elif number == 2:
                    playlist.export_lpl_file()
                elif number == 3:
                    playlist.export_boxarts()
                elif number == 4:
                    playlist.export_logos()
                elif number == 5:
                    playlist.export_snaps()
                elif number == 6:
                    playlist.export_titles()
                elif number == 7:
                    playlist.export_thumbnails()
                elif number == 8:
                    break
                else:
                    exit()
            except ValueError:
                exit()
