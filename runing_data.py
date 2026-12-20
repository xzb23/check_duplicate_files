from _in_package import *
import config


class HashInfo():
    # filepath: str
    hash_value: tuple[str, str] # hash_value, algorithm
    # algorithm: str
    size: int
    update_time: float
    file_count: int
    def __init__(self, hash_value: tuple[str, str], size: int, update_time: float):
        self.hash_value = hash_value
        self.size = size
        self.update_time = update_time
        self.file_count = 1

class FileInfoGroup(dict):
    def __getitem__(self, key) -> HashInfo:
        return super().__getitem__(key)
    def __setitem__(self, key, value: HashInfo):
        if self.__contains__(value.hash_value):
            self.__getitem__(value.hash_value).file_count += 1
            if value.update_time <= self.__getitem__(value.hash_value).update_time:
                return None
            else:
                self.__getitem__(value.hash_value).update_time = value.update_time
                return None
        return super().__setitem__(key, value)
    def get_sorted_key(self, getsortkeyfunc, reverse):
        return sorted(self, key=lambda key: getsortkeyfunc(self, key), reverse=reverse)

file_path_list: list[str] = []
hashs_info: FileInfoGroup = FileInfoGroup()

# hash_to_files: { (hash_value, algorithm): [filepath, ...] }
hash_to_files: dict[tuple[str, str], list[str]] = collections.defaultdict(list)