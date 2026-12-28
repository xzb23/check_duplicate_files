from ._in_package import *
from . import config
from .runing_data import FileInfoGroup


def ask_for_consent() -> bool:
    print(config.l10n_data.get_text("tip_ask_for_consent"), end=" ")
    user_in = input().strip()
    if user_in.lower() == "y":
        return True
    else: return False

def formatting_path(path: str) -> str:
    path = path.strip()
    path = path.replace("\\", "/")
    if path[-1] != "/":
            path += "/"
    if not os.path.exists(path):
        return None
    return path

def get_exe_dir(): # not lang func
    if getattr(sys, "frozen", False): # 被打包为可执行程序
        exe_dir = os.path.dirname(os.path.abspath(sys.executable))
    else:
        exe_dir = os.path.dirname(os.path.abspath(__file__))
    return formatting_path(exe_dir)

def get_config(config_key: str):
    cpf_path = config.exe_dir + "conf.dir" # cpf: config path file 指向配置目录路径的文件
    if config.configdir_path == None:
        match platform.system():
            case "Linux":
                if os.path.isfile(cpf_path):
                    with open(cpf_path, "r", encoding="utf-8") as cpf:
                        configdir_path = cpf.read().strip()
                else:
                    configdir_path = config.exe_dir + "conf.d/"
            case "Windows":
                if os.path.isfile(cpf_path):
                    with open(cpf_path, "r", encoding="utf-8") as cpf:
                        configdir_path = cpf.read().strip()
                else:
                    configdir_path = config.exe_dir + "conf.d/"
        config.configdir_path = formatting_path(configdir_path)
    if config.configdir_path == None:
        print(config.l10n_data.get_text("inquiry_newly_built_conf.d"))
        if ask_for_consent():
            with open(cpf_path, "w", encoding="utf-8") as cpf:
                cpf.write(configdir_path)
            os.mkdir(configdir_path)
            config.configdir_path = configdir_path
        return None
    config_path = config.configdir_path + config_key
    if not (os.path.isfile(config_path)):
        return None
    with open(config_path, "r", encoding="utf-8") as conf:
        conf_v = conf.read().strip()
    return conf_v

def safe_format(fmt_str: str, *args) -> str:
    try:
        return fmt_str.format(*args)
    except: return "__langerr__"

def add_unit(num: int) -> str:
    for unit in config.unit_list:
        if num >= 1024:
            num //= 1024
        else: 
            num = str(num)
            break
    return num+unit

def getsortkeyfunc_s(dict: FileInfoGroup, key):
    match config.sort_by_size_:
        case "1":
            return dict[key].size
        case "d":
            return dict[key].size * (dict[key].file_count-1)
        case "c":
            return dict[key].size * dict[key].file_count

def getsortkeyfunc_t(dict: FileInfoGroup, key):
    return dict[key].update_time