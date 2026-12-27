from ._in_package import *
from . import config
from . import common
from . import runing_data
from . import I18n


def traverse_dir(root_dir):
    print(config.l10n_data.get_text("tip_traverse_dir"))
    for path, dirs, files in os.walk(root_dir):
        path = common.formatting_path(path)
        for filename in files:
            runing_data.file_path_list.append(path + filename)
    print(common.safe_format(config.l10n_data.get_text("info_traverse_dir"), len(runing_data.file_path_list)))


def hash_files_from_glist(algorithm: typing.Callable):
    print(config.l10n_data.get_text("tip_hash_files_from_glist"))
    i = 0
    p_old_i = -1
    file_count = len(runing_data.file_path_list)
    print(f"\r0/{file_count}", end="")
    old_i_len = 1
    for f_path in runing_data.file_path_list:
        with open(f_path, "rb") as f:
            f_hash_ = hashlib.file_digest(f, algorithm)
            f_hash = f_hash_.hexdigest()
        file_stat = os.stat(f_path)
        runing_data.hash_to_files[(f_hash, algorithm.__name__)].append(f_path)
        runing_data.hashs_info[(f_hash, algorithm.__name__)] = (runing_data.HashInfo((f_hash, algorithm.__name__), file_stat.st_size, file_stat.st_mtime))
        i += 1
        if i % config.wait_c == 0:
            p_old_i = i
            if len(str(i)) > old_i_len:
                old_i_len = len(str(i))
                print(f"\r{i}/{file_count}", end="")
            print(f"\r{i}", end="")
    if p_old_i != -1 or i != p_old_i:
        print(f"\r{i}/{file_count}", end="")
    print()
    


def print_info(hashs_info: runing_data.FileInfoGroup = runing_data.hashs_info, hash2paths: dict = runing_data.hash_to_files):
    size_total = 0
    size_if_one = 0
    print_size_total = 0
    print_size_if_one = 0
    count = 0
    if config.sort_mode_dict[config.sort_mode] != None:
        hashs_info_sorted = hashs_info.get_sorted_key(config.sort_mode_dict[config.sort_mode][0], config.sort_mode_dict[config.sort_mode][1])
    else: hashs_info_sorted = hashs_info
    for t in hashs_info_sorted:
        this_file_count = hashs_info[t].file_count
        # file_stat = os.stat(hashs_info[t][0])
        # st_size = file_stat.st_size
        size_total += hashs_info[t].size * this_file_count
        size_if_one += hashs_info[t].size
        if hashs_info[t].size < config.flag_size:
            continue
        print_size_total += hashs_info[t].size * this_file_count
        print_size_if_one += hashs_info[t].size
        if this_file_count > 1:
            count += 1
            print(t, end="  ")
            for show_info in config.show_infos:
                match show_info:
                    case "size":
                        print(f"{show_info}: {common.add_unit(hashs_info[t].size)}", end=" ")
                    case "total_size":
                        print(f"{show_info}: {common.add_unit(hashs_info[t].size*this_file_count)}", end=" ")
                    case "duplicate_size":
                        print(f"{show_info}: {common.add_unit(hashs_info[t].size*(this_file_count-1))}", end=" ")
            print()
            for fp in hash2paths[t]:
                print("\t", fp)
            print()
    if count == 0:
        print(config.l10n_data.get_text("info_print_info_not_duplicate_msg"))

    size_duplicate = size_total - size_if_one
    print_size_duplicate = print_size_total - print_size_if_one

    size_total = common.add_unit(size_total)
    size_duplicate = common.add_unit(size_duplicate)
    print_size_total = common.add_unit(print_size_total)
    print_size_duplicate = common.add_unit(print_size_duplicate)
    print(config.l10n_data.get_text("info_print_info_duplicate_msg"), end="\t")
    print(f"\t{size_duplicate} / {size_total}")
    
    if config.flag_size > 0:
        print(common.safe_format(config.l10n_data.get_text("info_print_info_if_size-flag_duplicate_msg"), config.flag_size), end="\t")
        print(f"\t{print_size_duplicate} / {print_size_total}")


def reg_opts():
    parser = argparse.ArgumentParser()
    parser.add_argument("-P", "--path", default=None, required=False, help=config.l10n_data.get_text("help_path"))
    parser.add_argument("--fsize", default=None, required=False, help=config.l10n_data.get_text("help_fsize"))
    parser.add_argument("--sort", default=None, required=False, help=config.l10n_data.get_text("help_sort"))
    parser.add_argument("--size", action="store_true", help=config.l10n_data.get_text("help_size"))
    parser.add_argument("--total-size", action="store_true", help=config.l10n_data.get_text("help_total-size"))
    parser.add_argument("--duplicate-size", action="store_true", help=config.l10n_data.get_text("help_duplicate-size"))
    args = parser.parse_args()
    if args.path != None:
        config.work_dir = common.formatting_path(args.path)
        if config.work_dir == None:
            print("path_err")
            exit(-1) # path_err
    if args.fsize != None:
        config.flag_size = int(args.fsize)
    if args.sort != None:
        config.sort_mode = args.sort
        if config.sort_mode not in config.sort_mode_dict:
            print("sort_mode_err")
            exit(-2) # 其它用户输入错误
    if args.size or args.total_size or args.duplicate_size:
        if args.size:
            config.show_infos.append("size")
        if args.total_size:
            config.show_infos.append("total_size")
        if args.duplicate_size:
            config.show_infos.append("duplicate_size")
    else: config.show_infos.append("size")

def init():
    if not os.path.exists(config.work_dir):
        print("path_err")
        exit(-1)
    config.exe_dir = common.get_exe_dir()

    config.l10n_data = I18n.get_lang_file(config.lang)
    lang = common.get_config("lang")
    if lang != None:
        config.lang = lang
    config.l10n_data = I18n.get_lang_file(config.lang)
    reg_opts()
    config.sort_mode_dict["s+"] = (common.getsortkeyfunc_s, False)
    config.sort_mode_dict["s-"] = (common.getsortkeyfunc_s, True)
    config.sort_mode_dict["t+"] = (common.getsortkeyfunc_t, False)
    config.sort_mode_dict["t-"] = (common.getsortkeyfunc_t, True)

def main():
    init()

    traverse_dir(config.work_dir)
    hash_files_from_glist(hashlib.sha256)

    print_info()

if __name__ == "__main__":
    main()