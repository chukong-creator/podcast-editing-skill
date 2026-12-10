# 用 Codex 剪播客

[English](README.md) · **简体中文**

把一段播客录音或你已经剪好的版本交给 Codex，告诉它这次想改什么。装上 `edit-podcast` 后，你可以先试听一处改动，也可以从初剪做到混音和章节定位。**剪掉的那句、缩短的那口气、挪走的那段话，都能回到原声和剪后对照着听。**

## 它能帮我做什么？

| 你遇到的情况 | 你会拿到什么 |
|---|---|
| 一场对谈录了很久，想知道哪里可以剪 | 带时间的整期内容梳理。删段建议会说明那段讲了什么、剪掉会少什么、前后怎么接。 |
| 内容齐了，但有些地方拖沓或接得太急 | 原声和试剪对照。你可以听重说、停顿和换人接话的变化，再决定整期用多大力度。 |
| 自己剪到一半了，想请 Codex 接手 | 从你指定的手工稿继续。需要沿用旧章节、必留片段或剪辑意见时，先在新版核对位置。 |
| 正片剪好了，还差片头、配乐或音量 | 可试听的片头候选和混音对照。你选金句和顺序，导出时可以核对实际成片的响度与峰值。 |
| 导出了最终版，节目介绍的时间对不上 | 可以直接贴回节目介绍的章节时间。标题、分组和文案照原样保留。 |

## 先听一处，再决定要不要改整期

审听时，先打开最值得判断的几处。每项都能看为什么改、在两个版本的哪里，并对照试听。遇到调序，还能分别听新位置怎么进去、怎么出来，以及原位置抽走后怎么接。

你可以逐项选**保留这次修改、恢复原样、部分调整或待讨论**，也可以直接留言「气口再留长一点」。审完把意见导出交回 Codex，它就能按你听过的版本生成下一版。

![逐项审听页，展示原声、剪后、修改理由和决定按钮](docs/images/review-decisions.png)

<details>
<summary>看看怎么审一处调序</summary>

![调序审听页，展示原顺序、新顺序和三处接缝](docs/images/review-order.png)

</details>

截图使用合成示例。实际审听时，在页面中选择本机音频。页面在本机读取文件，并记录你对各处修改的意见。

## 我怎么开始？

把这句话复制给 Codex 安装。安装后开一个新会话，用 `$edit-podcast` 调用。

> 请从 https://github.com/chukong-creator/podcast-editing-skill 安装 skills/edit-podcast。如果本机已有同名 Skill，先比较并保留本地修改。

第一次用，拿自己的一小段录音试试。把文件放进项目后，说明哪份是底稿、哪些地方要留，以及这轮想改什么。

> 使用 $edit-podcast，只试剪这份录音的前 3 分钟。保留接话时的呼吸和笑声，给我原声和剪后的对照，我先听听力度。

已经有终稿，也可以直接从一件小事开始。

> 使用 $edit-podcast，以这份最终 MP3 为准，只核对节目介绍里的章节时间。

<details>
<summary>不用自己的录音，先体验审听页</summary>

在仓库根目录运行下面的命令，生成一份带合成音频的中文演示。

```sh
python3 skills/edit-podcast/scripts/make_review_demo.py ./review-demo --language zh-CN
```

打开新目录里的 `review.html`，选择同目录的 `original.wav` 和 `edited.wav`。英文界面用 `--language en`。每次演示使用新的输出目录。

</details>

## 使用条件

这是给 Codex 用的 Skill。实际转写、剪辑和导出依赖你本机或项目内可用的音频工具。录音保留原语言，审听界面提供简体中文和英文。方法来自两期真实的中文对谈剪辑。换语言或口音时，可以先试听一小段。 [验证记录](VALIDATION.md)

<details>
<summary>手动安装与开发</summary>

把 `skills/edit-podcast` 整个目录复制到 Codex 的用户 Skill 目录，默认是 `~/.codex/skills/`。已有同名目录时先比较并备份。

审核页演示只需 Python 标准库。音频定位与测量使用 FFmpeg 和 ffprobe，波形定位还需要 NumPy 和 SciPy。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
```

[Skill 入口](skills/edit-podcast/SKILL.md) · [声音后期](skills/edit-podcast/references/post-production.md) · [审核清单格式](skills/edit-podcast/references/review-page.md)

</details>
