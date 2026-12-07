from _in_package import *


class FilesInfo(typing.NamedTuple):
    filepath: str
    hash_value: str
    algorithm: str
    size: int
    update_time: float


file_path_list: list[str] = []
files_info: list[FilesInfo] = []

# hash_to_files: { (hash_value, algorithm): [filepath, ...] }
hash_to_files: dict[tuple[str, str], list[str]] = collections.defaultdict(list)