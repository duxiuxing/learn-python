# -- coding: UTF-8 --

import fnmatch
import os

from helper import Helper
from init_global_configs import Init_Global_Configs
from local_configs import LocalConfigs
from logo import Logo
from pathlib import Path
from PIL import Image

SNAP_WIDTH = 480
SNAP_HEIGHT = 360
LOGO_PNG_X = 120
LOGO_PNG_Y = 200


def create_logo_png(logo_path):
    logo_png = Image.new(
        "RGBA", (SNAP_WIDTH - LOGO_PNG_X, SNAP_HEIGHT - LOGO_PNG_Y), (0, 0, 0, 0)
    )
    src_logo = Logo.crop(logo_path)
    if src_logo.width < logo_png.width and src_logo.height < logo_png.height:
        print(
            "【警告】源 Logo 分辨率较低，建议使用更高分辨率的图片\n"
            f"{src_logo.width} x {src_logo.height}：{logo_path}"
        )

    dst_logo = None
    if src_logo.height == logo_png.height:
        if src_logo.width > logo_png.width:
            dst_logo_width = logo_png.width
            dst_logo_height = int(dst_logo_width * src_logo.height / src_logo.width)
            dst_logo = src_logo.resize((dst_logo_width, dst_logo_height))
        else:
            dst_logo = src_logo
    elif src_logo.height > logo_png.height:
        dst_logo_height = logo_png.height
        dst_logo_width = int(dst_logo_height * src_logo.width / src_logo.height)
        if dst_logo_width > logo_png.width:
            dst_logo_width = logo_png.width
            dst_logo_height = int(dst_logo_width * src_logo.height / src_logo.width)
        dst_logo = src_logo.resize((dst_logo_width, dst_logo_height))
    else:
        if src_logo.width > logo_png.width:
            dst_logo_width = logo_png.width
            dst_logo_height = int(dst_logo_width * src_logo.height / src_logo.width)
            dst_logo = src_logo.resize((dst_logo_width, dst_logo_height))
        else:
            dst_logo = src_logo

    x_dst_logo_offset = logo_png.width - dst_logo.width
    y_dst_logo_offset = int((logo_png.height - dst_logo.height) / 2)
    logo_png.paste(dst_logo, (x_dst_logo_offset, y_dst_logo_offset), mask=dst_logo)
    return logo_png


if __name__ == "__main__":
    Init_Global_Configs()

    src_logo_dir = None
    while True:
        src_logo_dir = LocalConfigs.repository_directory.joinpath("media\\logo")
        print("\n即将把源文件夹里的 Logo 文件和截屏文件进行合并")
        print(f"默认源文件夹路径：{src_logo_dir}")
        user_input = input("请确认源文件夹路径，使用默认路径请直接按回车 > ")
        if len(user_input) > 0:
            src_logo_dir = Path(user_input)

        if src_logo_dir.exists() and src_logo_dir.is_dir():
            break
        else:
            print(f"【错误】无效的源文件夹路径：{src_logo_dir}")
            continue

    src_snap_dir = src_logo_dir.parent.joinpath("snap")
    dst_snap_dir = src_logo_dir.parent.joinpath("snap-ps3")
    if not Helper.verify_exist_directory(dst_snap_dir):
        print(f"【错误】无效的目标文件夹路径：{dst_snap_dir}")
        exit()

    for png_file_name in os.listdir(src_snap_dir):
        if not fnmatch.fnmatch(png_file_name, "*.png"):
            continue

        dst_snap = Image.new("RGBA", (SNAP_WIDTH, SNAP_HEIGHT), (0, 0, 0, 0))

        src_snap = Image.open(src_snap_dir.joinpath(png_file_name))
        if src_snap.height > SNAP_HEIGHT:
            new_height = SNAP_HEIGHT
            new_width = int((new_height * src_snap.width) / src_snap.height)
            src_snap = src_snap.resize((new_width, new_height))
        dst_snap.paste(src_snap, (int((SNAP_WIDTH - src_snap.width) / 2), 0))

        logo_path = src_logo_dir.joinpath(png_file_name)
        logo_png = create_logo_png(logo_path)
        dst_snap.paste(logo_png, (LOGO_PNG_X, LOGO_PNG_Y), mask=logo_png)

        dst_snap_path = dst_snap_dir.joinpath(png_file_name)
        if dst_snap_path.exists() and dst_snap_path.is_file():
            dst_snap_path.unlink()
        dst_snap.save(dst_snap_path)
