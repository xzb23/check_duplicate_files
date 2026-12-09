from _in_package import *

flag_size: int = 0
work_dir: str = "."
sort_mode_list: list[str] = ["s+", "s-", "t+", "t-"] # s+(Ascend by size) s- t+(Ascend by update time) t-
sort_mode: str = "s-"
exe_dir: str

wait_c: int = 100

lang: str = "zh_cn"
l10n_data: I18n.I18nText

configdir_path: str = None

unit_list = ["Byte", "KiB", "MiB", "GiB", "TiB"]


import I18n