# 数据契约与辅助脚本

这些脚本不识别口癖、不替代听审、不自动渲染节目。它们负责最容易反复出错的时间线和文案更新。命令在仓库根目录执行；输出保存在当期目录或仓库外，不提交原声。

## 环境

Python 3.10+。`timeline.py` 只需标准库；`update_shownotes.py` 另需 ffprobe；`align_chapters.py` 需 FFmpeg、NumPy、SciPy。检查本机可用环境，使用独立虚拟环境安装 Skill 内的 `scripts/requirements.txt`（仓库根目录同名文件会引用它），不要改系统 Python。

## 采样级计划

```json
{
  "source": {"sha256": "64位十六进制真实哈希", "sample_rate": 44100, "frames": 441000},
  "base_cuts": [{"id": "B01", "start_sample": 44100, "end_sample": 66150}],
  "disabled_base_ids": {},
  "protected_ranges": [{"start_sample": 0, "end_sample": 44100}],
  "cuts": [
    {"id": "F01", "start_sample": 220500, "end_sample": 229320,
     "decision": "apply", "context_checked": true, "boundary_checked": true,
     "reason": "试剪核对后去掉相邻重复的一次，保留完整后句"}
  ]
}
```

区间是源文件**完整解码后的每声道采样帧**，左闭右开，不是字节、双声道样本总数或 ASR 毫秒。`frames` 由实际解码获取，不能只拿 MP3 容器时长乘采样率推算。

`base_cuts` 表示当前内容依据的既有剪口。若用户指定底稿本身已含内容删除，通常以该文件为新源，`base_cuts` 为空；不要把其他版本的剪口直接套进来。只有同一源哈希下的区间才能合并。

`cuts.decision` 为 apply / keep / review。apply 的语境与边界检查字段表示确实做过检查，不能为通过脚本而填值。脚本不证明声明真实，也不替代听感。

要恢复既有剪口，在 `disabled_base_ids` 写入 ID 与原因；只在当前修复授权范围内使用。新剪口与其重叠时，该部分声音仍然被删除，必须检查编译结果。保护段与任何有效剪口冲突都报错。

```sh
python skills/edit-chinese-podcast/scripts/timeline.py /path/to/plan.json --output /path/to/new-map.json
```

输出 `keeps`、`cuts`、实际移除帧数、输出帧数和待审核 ID。保留区间含源和输出起止，便于从一个原声一次渲染以及逆向定位。`source_to_output` 对被删位置返回 deleted，不得把其接点默认为有效章节；`output_to_source` 在拼接点返回后一个保留段并标注 join，复核时还需查看前一个段的结尾。

片头复制、调序、加入音乐或生成间隔不属于这个“只删除”模型。需要记录独立的播放片段清单（来源哈希、源区间、输出区间、片段类型）；不要硬塞进删除表。此时章节时间按实际最终成品重新核对。

## 波形定位候选

输入是旧版章节标题、旧版时间及新版搜索范围：

```json
[
  {"title": "章节原文", "reference_seconds": 300.0,
   "search_start": 65.0, "search_end": 800.0}
]
```

搜索范围针对锚点音频，不保证回推的章节起点一定在此范围内；负数或越界候选必须舍弃。工具保留多个匹配，不自行把输出写成“已核对”。范围可先宽后窄；正文搜索应考虑片头重复，并留出匹配窗口长度。

```sh
python skills/edit-chinese-podcast/scripts/align_chapters.py --reference /path/to/old.mp3 --target /path/to/final.mp3 --chapters /path/to/search.json --output /path/to/proposals.json
```

局部语义核对后，另建 [时间戳参考](timestamps.md) 中的 verified 清单。不得只因锚点分数高就把所有条目改为 verified。

## 只改时间

输入文案使用行首时间格式，例如 `01:23 标题` 或 `01:02:03 标题`。有加粗时间、表格时间等其他格式时先调整工具或用保留原格式的专门方式，不强行改正文配合工具。

```sh
python skills/edit-chinese-podcast/scripts/update_shownotes.py --input /path/to/shownotes.md --audio /path/to/final.mp3 --manifest /path/to/verified.json --output /path/to/shownotes-final.md
```

工具拒绝覆盖任何已有输出文件，拒绝修改音频或输入文案。标题、顺序、条数不匹配会报错，便于发现用户的并行修改。音频哈希和实测时长不符时，先重新确定版本，不用改清单数值绕过检查。

## 最少复核记录

候选记录应能回答：原位置、上下文、为什么改、实际怎么改、对应新版位置、依据是什么、如何撤回。停顿还记录原长、目标和实际保留长度／比例；语词还记录完整词是否删除及前后完整句；反馈记录用户试听版本和目标剪点。

用这套数据生成当期需要的 CSV、试听索引或说明即可，不要求每次产生大量固定文件。


## 逐项审核页面

页面生成、完整改动覆盖及意见交回使用 [审核页面契约](review-page.md)。删除表不能表达调序；调序必须另有前后片段顺序与接缝，并作为独立审核条目。
