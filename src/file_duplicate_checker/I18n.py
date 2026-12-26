from ._in_package import *
from . import config

class I18nText:
    langid: str
    i18n_data: dict[str:str]
    def __init__(self, langid: str, i18n_data: str):
        self.langid = langid
        self.i18n_data = i18n_data
        # return self
    def get_text(self, i18nid: str) -> str:
        if not (i18nid in self.i18n_data.keys()):
            return "__langerr__"
        return self.i18n_data[i18nid]
        

def get_lang_file(lang: str = config.lang):
    lang_file = config.exe_dir + f"lang/{lang}.lang"
    if not (os.path.isfile(lang_file)):
        return I18nText(lang, {})
    with open(lang_file, "r", encoding="utf-8") as lf:
        l10n_lines = lf.read().strip().split("\n")
    i18n_data = {}
    for l10n_line in l10n_lines:
        if len(l10n_line.split("=")) != 2:
            continue
        i18n_data[l10n_line.split("=")[0].strip()] = l10n_line.split("=")[1].strip()
    l10n_data = I18nText(lang, i18n_data)
    return l10n_data