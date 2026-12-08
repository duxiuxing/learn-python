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

    rom_file_title_filter = None

    rom_file_title = "jojo"
    # s1
    s_channel_configs = SChannelConfigs(rom_file_title, index=1)
    s_channel_configs.small_logo_configs.align = SBannerAlign.RightTop
    s_channel_configs.big_logo_configs.size = (190, 95)
    s_channel_configs.big_logo_configs.align = SBannerAlign.RightBottom
    s_channel_configs_list.append(s_channel_configs)
    # s2
    s_channel_configs = SChannelConfigs(rom_file_title, index=2)
    s_channel_configs.small_logo_configs.align = SBannerAlign.LeftTop
    s_channel_configs.big_logo_configs.size = (250, 125)
    s_channel_configs.big_logo_configs.align = SBannerAlign.Custom
    s_channel_configs.big_logo_configs.custom_left_top = (40, 104)
    s_channel_configs_list.append(s_channel_configs)
    # w
    w_channel_configs = WChannelConfigs(rom_file_title)
    w_channel_configs_list.append(w_channel_configs)

    rom_file_title = "jojoba"
    # s1
    s_channel_configs = SChannelConfigs(rom_file_title, index=1)
    s_channel_configs.small_logo_configs.align = SBannerAlign.RightTop
    s_channel_configs.big_logo_configs.size = (300, 150)
    s_channel_configs.big_logo_configs.align = SBannerAlign.Custom
    s_channel_configs.big_logo_configs.custom_left_top = (296, 122)
    s_channel_configs_list.append(s_channel_configs)
    # s2
    s_channel_configs = SChannelConfigs(rom_file_title, index=2)
    s_channel_configs.small_logo_configs.align = SBannerAlign.LeftTop
    s_channel_configs.big_logo_configs.size = (240, 120)
    s_channel_configs.big_logo_configs.align = SBannerAlign.Custom
    s_channel_configs.big_logo_configs.custom_left_top = (40, 106)
    s_channel_configs_list.append(s_channel_configs)
    # w
    w_channel_configs = WChannelConfigs(rom_file_title)
    w_channel_configs.small_logo_configs.align = WBannerAlign.RightTop
    w_channel_configs_list.append(w_channel_configs)

    rom_file_title = "redearth"
    # s
    s_channel_configs = SChannelConfigs(rom_file_title)
    s_channel_configs.small_logo_configs.align = SBannerAlign.LeftBottom
    s_channel_configs.big_logo_configs.size = (240, 120)
    s_channel_configs.big_logo_configs.align = SBannerAlign.Custom
    s_channel_configs.big_logo_configs.custom_left_top = (352, 16)
    s_channel_configs_list.append(s_channel_configs)
    # w
    w_channel_configs = WChannelConfigs(rom_file_title)
    w_channel_configs_list.append(w_channel_configs)

    rom_file_title = "sfiii"
    # s
    s_channel_configs = SChannelConfigs(rom_file_title)
    s_channel_configs.small_logo_configs.align = SBannerAlign.RightBottom
    s_channel_configs.big_logo_configs.size = (240, 120)
    s_channel_configs.big_logo_configs.align = SBannerAlign.Custom
    s_channel_configs.big_logo_configs.custom_left_top = (-24, 18)
    s_channel_configs_list.append(s_channel_configs)
    # w
    w_channel_configs = WChannelConfigs(rom_file_title)
    w_channel_configs.small_logo_configs.align = WBannerAlign.LeftTop
    w_channel_configs.big_logo_configs.size = (520, 260)
    w_channel_configs.big_logo_configs.align = WBannerAlign.Custom
    w_channel_configs.big_logo_configs.custom_left_top = (156, 40)
    w_channel_configs_list.append(w_channel_configs)

    rom_file_title = "sfiii2"
    # s
    s_channel_configs = SChannelConfigs(rom_file_title)
    s_channel_configs.small_logo_configs.align = SBannerAlign.RightTop
    s_channel_configs.big_logo_configs.size = (240, 120)
    s_channel_configs.big_logo_configs.align = SBannerAlign.LeftBottom
    s_channel_configs_list.append(s_channel_configs)
    # w
    w_channel_configs = WChannelConfigs(rom_file_title)
    w_channel_configs_list.append(w_channel_configs)

    rom_file_title = "sfiii3"
    # s2
    s_channel_configs = SChannelConfigs(rom_file_title, index=2)
    s_channel_configs.small_logo_configs.align = SBannerAlign.RightTop
    s_channel_configs_list.append(s_channel_configs)
    # w1
    w_channel_configs = WChannelConfigs(rom_file_title, index=1)
    w_channel_configs.small_logo_configs.align = WBannerAlign.RightTop
    w_channel_configs.big_logo_configs.size = (400, 200)
    w_channel_configs.big_logo_configs.align = WBannerAlign.Custom
    w_channel_configs.big_logo_configs.custom_left_top = (390, 84)
    w_channel_configs_list.append(w_channel_configs)
    # w2
    w_channel_configs = WChannelConfigs(rom_file_title, index=2)
    w_channel_configs_list.append(w_channel_configs)

    rom_file_title_filter = rom_file_title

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
