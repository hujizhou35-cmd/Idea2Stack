# 换电脑，怎么把复习进度也带走？

[English](example.md) · [中文主页](README.zh-CN.md)

**本例建议直接使用 Anki 桌面版。** 题目只需要导入一次，换电脑时迁移整个集合。用户能接受手动迁移，可以省下自建题库、复习算法和同步服务的工作。

本例由 Idea2Stack 测试中的建议整理而成。需求是虚构的，引用的项目和资料是真实的。2026 年 12 月 13 日核对了公开文档和源码，未安装、运行这两款软件。

## 决定选型的细节

用户有 280 张自制问答卡，用两列 UTF-8 文本保存，列之间用制表符隔开。安装时可以联网，平时要在一台 Windows 电脑上断网复习，不注册账号、不订阅。软件要能根据记忆情况安排复习，换电脑时还要记得每张卡下次何时出现。

用户说的“不想要服务器”，指的是**不想自己搭建和维护服务器**，可以接受软件内部在本机运行的服务。这个区别很重要。Anki 会[启动本地媒体服务](https://github.com/ankitects/anki/blob/26.11/qt/aqt/main.py#L1884-L1894)，[默认只监听本机地址](https://github.com/ankitects/anki/blob/26.11/qt/aqt/mediasrv.py#L203-L218)。如果电脑管理规定连本地监听也禁止，就得重新评估。

## 两款软件都能导入，区别在换机

| 核查事项 | Anki 桌面版 | Mnemosyne 2.11 |
| --- | --- | --- |
| 现成题目能用吗？ | [导入说明](https://docs.ankiweb.net/manual/importing/text-files)支持 UTF-8 和制表符分隔。先预览正反面。 | [读取源码](https://github.com/mnemosyne-proj/mnemosyne/blob/2.11/mnemosyne/libmnemosyne/file_formats/tsv.py#L34-L95)会把两列数据当作卡片正反面。 |
| 怎样保留进度？ | [完整集合包](https://docs.ankiweb.net/manual/exporting)包含所有牌组及复习安排。 | [卡片导出源码](https://github.com/mnemosyne-proj/mnemosyne/blob/2.11/mnemosyne/libmnemosyne/file_formats/mnemosyne2_cards.py#L134-L155)表明，普通导出会重置复习字段。不能只靠这份卡片文件换机。 |
| 容易忽略什么？ | 导入完整集合会替换目标配置中原有的卡片。 | 需要另外核实整库备份和恢复。此版本[首次设置界面](https://github.com/mnemosyne-proj/mnemosyne/blob/2.11/mnemosyne/pyqt_ui/getting_started_dlg.ui#L147-L156)默认勾选上传匿名日志。 |

如果能验证整库迁移，Mnemosyne 也值得考虑。这里优先选 Anki，因为官方文档明确说明了怎样保留复习安排。结论只针对这里核对的版本和导出方式。

## 留给后续使用者的注意事项

- **软件选择。** [免费桌面版](https://apps.ankiweb.net/)能根据回答情况安排下次复习。[AnkiWeb 账号用于同步](https://docs.ankiweb.net/manual/syncing)，[本机学习可以不注册](https://forums.ankiweb.net/t/what-is-userid/14780)。这个场景没有理由再开发一套界面、账号系统和后端。
- **题目导入。** 保留原始 TSV 文件。先预览几条中文题目，检查分隔符、问题和答案的位置，再看看首列重复时会怎样处理。只对总行数，可能发现不了重复处理的问题。
- **换机迁移。** [备份集合](https://docs.ankiweb.net/manual/backups)并保留第二份副本。导出 `.colpkg` 文件，有图片或音频时一并打包。先在新的空白用户配置里恢复，核对卡片数量，并抽查几张卡的最近复习记录和下次复习时间。确认无误前保留旧电脑上的原件。
- **什么情况要重新评估。** 要求手机自动同步时，需要重新讨论账号和数据存放位置。多人共同改题、成绩互相保密时，还要核实权限和冲突处理。

**尚未验证的部分**包括在用户电脑上实际断网刷题、导入全部题目和完整恢复。上面的核对方法是建议，尚未取得实测结果。
