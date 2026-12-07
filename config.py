from _in_package import *

flag_size: int = 0
work_dir: str = "."
sort_mode: str = "s-" # s+(Ascend by size) s- t+(Ascend by update time) t-
exe_dir: str

wait_c: int = 100

lang: str = "zh_cn"
l10n_data: I18n.I18nText

configdir_path: str = None

unit_list = ["Byte", "KiB", "MiB", "GiB", "TiB"]


import I18n