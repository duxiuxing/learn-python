# -- coding: UTF-8 --

from init_global_configs import Init_Global_Configs
from wii_standard_channel import (
    s_channel_configs_list,
    SBannerAlign,
    SBannerSmallLogoConfigs,
    SBannerBigLogoConfigs,
    SChannelConfigs,
    SChannel,
)
from wii_wide_channel import (
    w_channel_configs_list,
    WBannerAlign,
    WBannerSmallLogoConfigs,
    WBannerBigLogoConfigs,
    WChannelConfigs,
    WChannel,
)

if __name__ == "__main__":
    Init_Global_Configs()
    SChannelConfigs.icon_png_name = "IconVCPic.png"
    WChannelConfigs.icon_png_name = "IconVCPic.png"

    rom_file_title_filter = None

    rom_file_title = "samsho"
    # s
    s_channel_configs = SChannelConfigs(rom_file_title)
    s_channel_configs.small_logo_configs.align = SBannerAlign.LeftTop
    s_channel_configs.big_logo_configs.align = SBannerAlign.Blank
    s_channel_configs_list.append(s_channel_configs)
    # w
    w_channel_configs = WChannelConfigs(rom_file_title)
    w_channel_configs.small_logo_configs.align = WBannerAlign.LeftTop
    w_channel_configs.big_logo_configs.size = (370, 185)
    w_channel_configs.big_logo_configs.align = WBannerAlign.Custom
    w_channel_configs.big_logo_configs.custom_left_top = (40, 73)
    w_channel_configs_list.append(w_channel_configs)

    rom_file_title = "samsho2"
    # s1
    s_channel_configs = SChannelConfigs(rom_file_title, index=1)
    s_channel_configs.small_logo_configs.align = SBannerAlign.LeftTop
    s_channel_configs.big_logo_configs.align = SBannerAlign.Blank
    s_channel_configs_list.append(s_channel_configs)
    # w1
    w_channel_configs = WChannelConfigs(rom_file_title, index=1)
    w_channel_configs.small_logo_configs.align = WBannerAlign.Blank
    w_channel_configs.big_logo_configs.align = WBannerAlign.Blank
    w_channel_configs_list.append(w_channel_configs)
    # w2
    w_channel_configs = WChannelConfigs(rom_file_title, index=2)
    w_channel_configs.small_logo_configs.align = WBannerAlign.LeftTop
    w_channel_configs.big_logo_configs.align = WBannerAlign.Blank
    w_channel_configs_list.append(w_channel_configs)

    rom_file_title = "samsho3"
    # s
    s_channel_configs = SChannelConfigs(rom_file_title)
    s_channel_configs.small_logo_configs.align = SBannerAlign.LeftBottom
    s_channel_configs.big_logo_configs.size = (220, 110)
    s_channel_configs.big_logo_configs.align = SBannerAlign.Custom
    s_channel_configs.big_logo_configs.custom_left_top = (355, 225)
    s_channel_configs_list.append(s_channel_configs)
    # w
    w_channel_configs = WChannelConfigs(rom_file_title)
    w_channel_configs.small_logo_configs.align = WBannerAlign.Blank
    w_channel_configs.big_logo_configs.align = WBannerAlign.Blank
    w_channel_configs_list.append(w_channel_configs)

    rom_file_title_filter = rom_file_title

    rom_file_title = "samsho4"
    # s
    s_channel_configs = SChannelConfigs(rom_file_title)
    s_channel_configs.small_logo_configs.align = SBannerAlign.RightBottom
    s_channel_configs.big_logo_configs.size = (220, 110)
    s_channel_configs.big_logo_configs.align = SBannerAlign.Custom
    s_channel_configs.big_logo_configs.custom_left_top = (20, 90)
    s_channel_configs_list.append(s_channel_configs)
    # w1
    w_channel_configs = WChannelConfigs(rom_file_title, index=1)
    w_channel_configs.small_logo_configs.align = WBannerAlign.Blank
    w_channel_configs.big_logo_configs.align = WBannerAlign.Blank
    w_channel_configs_list.append(w_channel_configs)
    # w2
    w_channel_configs = WChannelConfigs(rom_file_title, index=2)
    w_channel_configs.small_logo_configs.align = WBannerAlign.LeftTop
    w_channel_configs.big_logo_configs.size = (400, 200)
    w_channel_configs.big_logo_configs.align = WBannerAlign.Custom
    w_channel_configs.big_logo_configs.custom_left_top = (20, 66)
    w_channel_configs_list.append(w_channel_configs)

    rom_file_title = "samsho5"
    # s
    s_channel_configs = SChannelConfigs(rom_file_title)
    s_channel_configs.small_logo_configs.align = SBannerAlign.LeftTop
    s_channel_configs.big_logo_configs.size = (220, 110)
    s_channel_configs.big_logo_configs.align = SBannerAlign.RightBottom
    s_channel_configs_list.append(s_channel_configs)
    # w
    w_channel_configs = WChannelConfigs(rom_file_title)
    w_channel_configs.small_logo_configs.align = WBannerAlign.Blank
    w_channel_configs.big_logo_configs.align = WBannerAlign.Blank
    w_channel_configs_list.append(w_channel_configs)

    rom_file_title = "samsh5sp"
    # s1
    s_channel_configs = SChannelConfigs(rom_file_title, index=1)
    s_channel_configs.small_logo_configs.align = SBannerAlign.RightBottom
    s_channel_configs.big_logo_configs.size = (150, 75)
    s_channel_configs.big_logo_configs.align = SBannerAlign.Custom
    s_channel_configs.big_logo_configs.custom_left_top = (8, 8)
    s_channel_configs_list.append(s_channel_configs)
    # s2
    s_channel_configs = SChannelConfigs(rom_file_title, index=2)
    s_channel_configs.small_logo_configs.align = SBannerAlign.LeftBottom
    s_channel_configs.big_logo_configs.size = (160, 80)
    s_channel_configs.big_logo_configs.align = SBannerAlign.Custom
    s_channel_configs.big_logo_configs.custom_left_top = (422, 8)
    s_channel_configs_list.append(s_channel_configs)
    # w
    w_channel_configs = WChannelConfigs(rom_file_title)
    w_channel_configs.small_logo_configs.align = WBannerAlign.LeftTop
    w_channel_configs.big_logo_configs.size = (240, 120)
    w_channel_configs.big_logo_configs.align = WBannerAlign.Custom
    w_channel_configs.big_logo_configs.custom_left_top = (480, 200)
    w_channel_configs_list.append(w_channel_configs)

    # rom_file_title_filter = rom_file_title

    for configs in s_channel_configs_list:
        if rom_file_title_filter is None:
            SChannel(configs).create_png()
        elif rom_file_title_filter == configs.rom_file_title:
            SChannel(configs).create_png()

    for configs in w_channel_configs_list:
        if rom_file_title_filter is None:
            WChannel(configs).create_png()
        elif rom_file_title_filter == configs.rom_file_title:
            WChannel(configs).create_png()
