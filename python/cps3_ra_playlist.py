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
cps3_rom_list = [
    # C - 赤色大地
    Rom("redearth.zip"),
    # J - 街头霸王3[.1] 新纪元
    Rom("sfiii.zip", crc32="809A9658"),
    # J - 街头霸王3[.2] 二度冲击 - 巨型打击
    Rom("sfiii2.zip"),
    # J - 街头霸王3[.3] 三度冲击 - 未来战斗
    Rom("sfiii3.zip"),
    # J - 街头霸王3[.3] 三度冲击 - 未来战斗(宽屏版)
    Rom("sfiii3ws.zip"),
    # J - JOJO的奇妙冒险[1]
    Rom("jojo.zip", crc32="7B74BE6D"),
    # J - JOJO的奇妙冒险[2] 未来遗产
    Rom("jojoba.zip", crc32="9A06A533"),
]

if __name__ == "__main__":
    Init_Global_Configs()

    fbn_rom_list = cps3_rom_list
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
                fbn_light_rom_list = []
                for rom in fbn_rom_list:
                    if rom.file_name == "sfiii3ws.zip":
                        # PS3 不支持 J - 街头霸王3[.3] 三度冲击 - 未来战斗(宽屏版)
                        continue
                    fbn_light_rom_list.append(rom)
                configs = RA_PlaylistConfigs(fbn_light_rom_list, Platform.PS3)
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

    lpl_file_name = Path("Disc - CP System III.lpl")
    lpl_to_boxarts_folder[lpl_file_name] = "boxart-disc"
    lpl_to_logos_folder[lpl_file_name] = "logo-disc"

    lpl_file_name = Path("Ring - CP System III.lpl")
    lpl_to_boxarts_folder[lpl_file_name] = "boxart-ring"
    lpl_to_logos_folder[lpl_file_name] = "logo-ring"

    lpl_file_name = Path("Stuartc49 - CP System III.lpl")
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

                for item in playlist.get_item_list():
                    # 修改 J - 街头霸王3.3 未来战斗(宽屏版)的 label
                    if item.crc32 == "CF8E6FA9":
                        if configs.item_label_type is LabelType.EN:
                            item.label = item.label + "(Widescreen)"
                        if configs.item_label_type is LabelType.ZHCN:
                            item.label = item.label + "(宽屏版)"
                        break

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
