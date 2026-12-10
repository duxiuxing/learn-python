# -- coding: UTF-8 --

from enum import Enum


class LabelType(Enum):
    EN = 1
    ZHCN = 2


class RA_PlaylistItem:
    def __init__(
        self,
        path,
        label,
        crc32,
        db_name,
    ):
        self.path = path
        self.label = label
        self.crc32 = crc32
        self.db_name = db_name
