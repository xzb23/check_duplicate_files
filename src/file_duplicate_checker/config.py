from ._in_package import *

flag_size: int = 0
work_dir: str = "."

sort_mode: str | None = None
sort_by_: typing.Callable
sort_rule_: bool
sort_by_size_: str

show_infos = []

exe_dir: str

wait_c: int = 100

lang: str = "en"
l10n_data: "I18n.I18nText"

configdir_path: str = None

unit_list = ["Byte", "KiB", "MiB", "GiB", "TiB"]


if typing.TYPE_CHECKING:
    from . import I18n