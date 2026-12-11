# -- coding: UTF-8 --

from game import Game
from games_db import GamesDB
from init_global_configs import Init_Global_Configs
from local_configs import LocalConfigs
from pathlib import Path
from ra_configs import Platform, RA_Configs
from ra_playlist import RA_Playlist
from ra_playlist_configs import RA_PlaylistConfigs
from ra_playlist_item import LabelType, RA_PlaylistItem
from rom import Rom
from roms_db import RomsDB
from wiiflow_configs import WiiFlow_Configs

cps2_rom_list = [
    # # - 1944 征服世界
    Rom("1944.zip", crc32="D3CD25F2"),
    # # - 19XX 命运否决战
    Rom("19xx.zip", crc32="A3DDB605"),
    # C - 超强魔法气泡
    Rom("mpang.zip"),
    # C - 超级口袋战士
    Rom("sgemf.zip"),
    # C - 超级街头霸王2 加速版
    Rom("ssf2t.zip"),
    # C - 超级街头霸王2 周年纪念版
    Rom("hsf2.zip"),
    # C - 超级街头霸王2 新挑战者
    Rom("ssf2.zip", crc32="9F57BB3F"),
    # C - 超级魔法大作战
    Rom("dimahoo.zip"),
    # E - 恶魔战士 午夜斗士
    Rom("dstlk.zip"),
    # H - 火星矩阵 超固体射击
    Rom("mmatrix.zip"),
    # H - 环保战士
    Rom("ecofghtr.zip"),
    # J - 机甲战士 全金属狂潮
    Rom("cybots.zip"),
    # J - 街霸方块
    Rom("spf2t.zip", crc32="CB27EBA0"),
    # K - 卡普空运动俱乐部
    Rom("csclub.zip"),
    # L - 洛克人1 力量之战 (CPS2版)
    Rom("mmancp2u.zip"),
    # L - 洛克人2 力量对决
    Rom("megaman2.zip"),
    # L - 龙与地下城1 毁灭之塔
    Rom("ddtod.zip"),
    # L - 龙与地下城2 暗黑秘影
    Rom("ddsom.zip"),
    # M - 漫威对卡普空 超级英雄乱斗
    Rom("mvsc.zip"),
    # M - 漫威超级英雄
    Rom("msh.zip"),
    # M - 漫威超级英雄对街头霸王
    Rom("mshvsf.zip"),
    # N - 能源之岚
    Rom("progear.zip"),
    # Q - 千兆之翼
    Rom("gigawing.zip"),
    # Q - 雀国志 霸王的采牌
    Rom("jyangoku.zip"),
    # S - 少年街霸1 斗士的梦想
    Rom("sfa.zip"),
    # S - 少年街霸2
    Rom("sfa2.zip"),
    # S - 少年街霸2 Alpha
    Rom("sfz2al.zip"),
    # S - 少年街霸3
    Rom("sfa3.zip"),
    # S - 摔角霸王2 连环爆裂
    Rom("ringdest.zip"),
    # W - 问答七彩梦 虹色町的奇迹
    Rom("qndream.zip"),
    # X - X战警 磁场原子人
    Rom("xmcota.zip"),
    # X - X战警对街头霸王
    Rom("xmvsf.zip"),
    # X - 吸血鬼猎人1 恶魔的复仇
    Rom("nwarr.zip"),
    # X - 吸血鬼猎人2 恶魔的复仇
    Rom("vhunt2.zip"),
    # X - 恶魔救世主1 吸血鬼之王
    Rom("vsav.zip"),
    # X - 恶魔救世主2 吸血鬼之王
    Rom("vsav2.zip"),
    # Y - 异形对铁血战士
    Rom("avsp.zip", "4BFE3F71"),
    # Y - 益智麻将牌 长江
    Rom("choko.zip"),
    # Z - 战斗回路
    Rom("batcir.zip"),
    # Z - 智力循环2
    Rom("pzloop2.zip"),
    # Z - 装甲战士
    Rom("armwar.zip"),
]

if __name__ == "__main__":
    Init_Global_Configs()

    fbn_rom_list = cps2_rom_list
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

    lpl_file_name = Path("Ring - CP System II.lpl")
    lpl_to_boxarts_folder[lpl_file_name] = "boxart-ring"
    lpl_to_logos_folder[lpl_file_name] = "logo-ring"

    lpl_file_name = Path("Stuartc49 - CP System II.lpl")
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
                if lpl_file_name == Path("Ring - CP System II.lpl"):
                    new_rom_list = []
                    rom_file_name_list = ["choko.zip", "jyangoku.zip", "qndream.zip"]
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
