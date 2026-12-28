from . import config
from . import common

def set_sort_mode():
    if not config.sort_mode:
        return
    dict_sort_by_ = {"s": common.getsortkeyfunc_s, "t": common.getsortkeyfunc_t}
    dict_sort_rule_ = {"+": False, "-": True}
    lst_sort_by_size_ = ["1", "d", "c"]
    match len(config.sort_mode):
        case 2:
            index_sort_by_size_ = -1
            index_sort_by_ = 0
            index_sort_rule_ = 1
        case 3:
            index_sort_by_size_ = 0
            index_sort_by_ = 1
            index_sort_rule_ = 2
        case _:
            print("sort_mode_err")
            exit(-2)
    if (config.sort_mode[index_sort_by_] in dict_sort_by_
        and config.sort_mode[index_sort_rule_] in dict_sort_rule_):
        config.sort_by_ = dict_sort_by_[config.sort_mode[index_sort_by_]] # s: sort by size, t: sort by updatetime
        config.sort_rule_ = dict_sort_rule_[config.sort_mode[index_sort_rule_]]  # +: ascending, -: descending
    else: 
        print("sort_mode_err")
        exit(-2)
    if index_sort_by_size_ == -1:
        config.sort_by_size_ = "d"
    elif config.sort_mode[index_sort_by_size_] in lst_sort_by_size_:
        config.sort_by_size_ = config.sort_mode[index_sort_by_size_]  # 1: onefile, d: duplicate size, total size