from ._in_package import *
from . import config

class I18nText(dict[str, str]):
    def get_text(self, i18nid: str) -> str:
        if not (i18nid in self.keys()):
            return "__langerr__"
        l10n_text = self[i18nid]
        l10n_text = l10n_text.split("\\n")
        if len(l10n_text) >= 2:
            l10n_text = "\n├ ".join(l10n_text[:-1]) + "\n└ " + l10n_text[-1]
        else:
            l10n_text = l10n_text[0]
        return l10n_text
        

def get_lang_file(lang: str = config.lang):
    lang_file = config.exe_dir + f"lang/{lang}.lang"
    if not (os.path.isfile(lang_file)):
        return I18nText()
    with open(lang_file, "r", encoding="utf-8") as lf:
        l10n_lines = lf.read().strip().split("\n")
    l10n_data: I18nText = I18nText()
    for l10n_line in l10n_lines:
        if len(l10n_line.split("=")) != 2:
            continue
        l10n_data[l10n_line.split("=")[0].strip()] = l10n_line.split("=")[1].strip()
    return l10n_data