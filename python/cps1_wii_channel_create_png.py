# -- coding: UTF-8 --

from init_global_configs import Init_Global_Configs
from wii_standard_channel import (
    SBannerAlign,
    SBannerSmallLogoConfigs,
    SBannerBigLogoConfigs,
    SChannelConfigs,
    SChannel,
)
from wii_wide_channel import (
    WBannerAlign,
    WBannerSmallLogoConfigs,
    WBannerBigLogoConfigs,
    WChannelConfigs,
    WChannel,
)

if __name__ == "__main__":
    Init_Global_Configs()

    rom_file_title_filter = None

    rom_file_title = "1941"
    # s
    sc_configs = SChannelConfigs(rom_file_title)
    sc_configs.small_logo_configs.align = SBannerAlign.LeftTop
    sc_configs.big_logo_configs.size = (160, 80)
    sc_configs.big_logo_configs.align = SBannerAlign.RightBottom
    SChannel.add_configs(sc_configs)
    # w
    wc_configs = WChannelConfigs(rom_file_title)
    wc_configs.small_logo_configs.align = WBannerAlign.RightTop
    wc_configs.big_logo_configs.align = WBannerAlign.Blank
    WChannel.add_configs(wc_configs)

    rom_file_title = "3wonders"
    # s
    sc_configs = SChannelConfigs(rom_file_title)
    sc_configs.small_logo_configs.align = SBannerAlign.LeftTop
    sc_configs.big_logo_configs.size = (220, 110)
    sc_configs.big_logo_configs.align = SBannerAlign.Custom
    sc_configs.big_logo_configs.custom_left_top = (406, 214)
    SChannel.add_configs(sc_configs)
    # w
    wc_configs = WChannelConfigs(rom_file_title)
    wc_configs.small_logo_configs.align = WBannerAlign.RightBottom
    wc_configs.big_logo_configs.align = WBannerAlign.Blank
    WChannel.add_configs(wc_configs)

    rom_file_title = "captcomm"
    # s1
    sc_configs = SChannelConfigs(rom_file_title, index=1)
    sc_configs.small_logo_configs.align = SBannerAlign.RightTop
    sc_configs.big_logo_configs.size = (280, 140)
    sc_configs.big_logo_configs.align = SBannerAlign.Custom
    sc_configs.big_logo_configs.custom_left_top = (278, 134)
    SChannel.add_configs(sc_configs)
    # s2
    sc_configs = SChannelConfigs(rom_file_title, index=2)
    sc_configs.small_logo_configs.align = SBannerAlign.RightBottom
    sc_configs.big_logo_configs.align = SBannerAlign.Blank
    SChannel.add_configs(sc_configs)
    # w1
    wc_configs = WChannelConfigs(rom_file_title, index=1)
    wc_configs.small_logo_configs.align = WBannerAlign.BottomCenter
    wc_configs.big_logo_configs.size = (480, 240)
    wc_configs.big_logo_configs.align = WBannerAlign.Custom
    wc_configs.big_logo_configs.custom_left_top = (175, 110)
    WChannel.add_configs(wc_configs)
    # w2
    wc_configs = WChannelConfigs(rom_file_title, index=2)
    wc_configs.small_logo_configs.align = WBannerAlign.Blank
    wc_configs.big_logo_configs.align = WBannerAlign.Blank
    WChannel.add_configs(wc_configs)

    rom_file_title = "dino"
    # s1
    sc_configs = SChannelConfigs(rom_file_title, index=1)
    sc_configs.small_logo_configs.align = SBannerAlign.LeftTop
    sc_configs.big_logo_configs.size = (240, 120)
    sc_configs.big_logo_configs.align = SBannerAlign.LeftBottom
    SChannel.add_configs(sc_configs)
    # s2
    sc_configs = SChannelConfigs(rom_file_title, index=2)
    sc_configs.small_logo_configs.align = SBannerAlign.RightTop
    sc_configs.big_logo_configs.align = SBannerAlign.Blank
    SChannel.add_configs(sc_configs)
    # w1
    wc_configs = WChannelConfigs(rom_file_title, index=1)
    wc_configs.small_logo_configs.align = WBannerAlign.LeftTop
    wc_configs.big_logo_configs.align = WBannerAlign.Blank
    WChannel.add_configs(wc_configs)
    # w2
    wc_configs = WChannelConfigs(rom_file_title, index=2)
    wc_configs.small_logo_configs.align = WBannerAlign.Blank
    wc_configs.big_logo_configs.align = WBannerAlign.Blank
    WChannel.add_configs(wc_configs)

    rom_file_title = "ffight"
    # s1
    sc_configs = SChannelConfigs(rom_file_title, index=1)
    sc_configs.small_logo_configs.align = SBannerAlign.LeftTop
    sc_configs.big_logo_configs.size = (337, 210)
    sc_configs.big_logo_configs.align = SBannerAlign.Custom
    sc_configs.big_logo_configs.custom_left_top = (10, 72)
    SChannel.add_configs(sc_configs)
    # s2
    sc_configs = SChannelConfigs(rom_file_title, index=2)
    sc_configs.small_logo_configs.align = SBannerAlign.LeftBottom
    sc_configs.big_logo_configs.size = (300, 150)
    sc_configs.big_logo_configs.align = SBannerAlign.Custom
    sc_configs.big_logo_configs.custom_left_top = (340, 110)
    SChannel.add_configs(sc_configs)
    # s3
    sc_configs = SChannelConfigs(rom_file_title, index=3)
    sc_configs.small_logo_configs.align = SBannerAlign.RightTop
    sc_configs.big_logo_configs.size = (140, 118)
    sc_configs.big_logo_configs.align = SBannerAlign.LeftBottom
    SChannel.add_configs(sc_configs)
    # w
    wc_configs = WChannelConfigs(rom_file_title)
    wc_configs.small_logo_configs.align = WBannerAlign.RightTop
    wc_configs.big_logo_configs.align = WBannerAlign.Blank
    WChannel.add_configs(wc_configs)

    rom_file_title = "sf2"
    # s
    sc_configs = SChannelConfigs(rom_file_title)
    sc_configs.small_logo_configs.align = SBannerAlign.RightBottom
    sc_configs.big_logo_configs.size = (340, 170)
    sc_configs.big_logo_configs.align = SBannerAlign.Custom
    sc_configs.big_logo_configs.custom_left_top = (240, 80)
    SChannel.add_configs(sc_configs)
    # w
    wc_configs = WChannelConfigs(rom_file_title)
    wc_configs.small_logo_configs.align = WBannerAlign.LeftTop
    wc_configs.big_logo_configs.size = (400, 200)
    wc_configs.big_logo_configs.align = WBannerAlign.Custom
    wc_configs.big_logo_configs.custom_left_top = (60, 80)
    WChannel.add_configs(wc_configs)

    rom_file_title = "sf2ce"
    # s
    sc_configs = SChannelConfigs(rom_file_title)
    sc_configs.small_logo_configs.align = SBannerAlign.RightBottom
    sc_configs.big_logo_configs.size = (340, 170)
    sc_configs.big_logo_configs.align = SBannerAlign.Custom
    sc_configs.big_logo_configs.custom_left_top = (240, 80)
    SChannel.add_configs(sc_configs)
    # w
    wc_configs = WChannelConfigs(rom_file_title)
    wc_configs.small_logo_configs.align = WBannerAlign.LeftTop
    wc_configs.big_logo_configs.size = (400, 200)
    wc_configs.big_logo_configs.align = WBannerAlign.Custom
    wc_configs.big_logo_configs.custom_left_top = (60, 80)
    WChannel.add_configs(wc_configs)

    rom_file_title = "sf2hf"
    # s
    sc_configs = SChannelConfigs(rom_file_title)
    sc_configs.small_logo_configs.align = SBannerAlign.RightBottom
    sc_configs.big_logo_configs.size = (340, 170)
    sc_configs.big_logo_configs.align = SBannerAlign.Custom
    sc_configs.big_logo_configs.custom_left_top = (240, 80)
    SChannel.add_configs(sc_configs)
    # w
    wc_configs = WChannelConfigs(rom_file_title)
    wc_configs.small_logo_configs.align = WBannerAlign.LeftTop
    wc_configs.big_logo_configs.size = (400, 200)
    wc_configs.big_logo_configs.align = WBannerAlign.Custom
    wc_configs.big_logo_configs.custom_left_top = (60, 80)
    WChannel.add_configs(wc_configs)

    rom_file_title = "unsquad"
    # s
    sc_configs = SChannelConfigs(rom_file_title)
    sc_configs.small_logo_configs.align = SBannerAlign.RightTop
    sc_configs.big_logo_configs.size = (240, 120)
    sc_configs.big_logo_configs.align = SBannerAlign.Custom
    sc_configs.big_logo_configs.custom_left_top = (330, 230)
    SChannel.add_configs(sc_configs)
    # w
    wc_configs = WChannelConfigs(rom_file_title)
    wc_configs.small_logo_configs.align = WBannerAlign.Blank
    wc_configs.big_logo_configs.align = WBannerAlign.Blank
    WChannel.add_configs(wc_configs)

    rom_file_title_filter = rom_file_title

    SChannel.create_pngs(rom_file_title_filter)
    WChannel.create_pngs(rom_file_title_filter)
