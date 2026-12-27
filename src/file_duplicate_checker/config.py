from ._in_package import *

flag_size: int = 0
work_dir: str = "."
sort_mode_dict: dict[str, tuple[typing.Callable, bool] | None] = {"default": None, 
    "s+": (None, False), "s-": (None, True), "t+": (None, False), "t-": (None, True)} # s+(Ascend by size) s- t+(Ascend by update time) t-
sort_mode: str = "default"
show_infos = []

exe_dir: str

wait_c: int = 100

lang: str = "en"
l10n_data: "I18n.I18nText"

configdir_path: str = None

unit_list = ["Byte", "KiB", "MiB", "GiB", "TiB"]


if typing.TYPE_CHECKING:
    from . import I18n