重复文件检查工具
===
# 功能
通过检查指定路径下所有文件的散列值查找重复文件

# 安装
## pip
### 环境要求
- python3.11+
### 使用方法
1. 使用 `pypi` 安装\
`pip install file-duplicate-checker`\
或者从 [whl文件](https://github.com/xzb23/check_duplicate_files/releases) 安装\
`pip install file_duplicate_checker.whl`
2. 在终端中执行\
`file-duplicate-checker [--help]`\
或者 `dupfilecheck [--help]`

## 从源代码安装
### 环境要求
- python3.11+
### 使用方法
1. 拉取代码\
`git clone https://github.com/xzb23/check_duplicate_files.git`
2. 安装 `pip install -e .`
3. 在终端中执行\
`file-duplicate-checker [--help]`\
或者 `dupfilecheck [--help]`

## 可执行文件（仅Windows提供）
### 使用方法
1. 下载程序并解压到空目录
2. 添加环境变量（可选）
3. 在终端中执行\
`file_duplicate_checker [--help]`

# 参数选项
``` shell
usage: python.exe E:\Project\check_duplicate_files\.venv\Scripts\dupfilecheck [-h] [-P PATH] [--fsize FSIZE] [--sort SORT] [--size]
                                                                              [--total-size] [--duplicate-size]

通过检查指定路径下所有文件的散列值查找重复文件的工具

options:
  -h, --help        show this help message and exit
  -P, --path PATH   指定检查的目录, 默认当前工作目录
  --fsize FSIZE     只打印文件大小不小于fsize Byte的重复文件
  --sort SORT       重新排序输出列表。
                    ├ s+ / s-: 按文件大小升序 / 降序;
                    ├ t+ / t-: 按修改时间升序 / 降序;
                    ├ 1s+ / ds+ / cs+: 在每个相同文件组内，分别按单文件大小 / 重复部分大小 / 总大小排序。
                    └ 默认不重新排序。
  --size            输出时展示每个文件大小
  --total-size      输出时展示每个重复文件组总大小
  --duplicate-size  输出时展示每个重复文件组重复部分大小
```

# 更新计划
- [ ] ~~GUI界面（Windows）~~
- [ ] 一键清理/整理重复文件
- [x] 支持对结果列表重排序
- [x] I18n