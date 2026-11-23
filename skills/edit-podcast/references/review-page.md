# 可操作审核页面：清单、生成与意见交回

`assets/review-page.html` 是随 Skill 安装的页面模板。生成器仅用 Python 标准库，不上传音频；输出独立 HTML，可直接用现代浏览器打开。浏览器需支持 Web Crypto、Blob 音频和文件选择，反馈缓存受浏览器存储策略影响；导出文件才是可交回的记录。

## 生成

```sh
python3 scripts/build_review.py /path/to/review-manifest.json --output /path/to/review.html --language en
```

界面支持 `--language en` 和 `--language zh-CN`（默认）。选择用户的审核沟通语言，已明确的偏好不重复询问。英文界面翻译按钮、筛选、状态及错误提示，不翻译清单内容；同一清单生成的中英文页面使用相同内容指纹，意见可兼容导入。

在 Skill 目录执行，或使用脚本完整路径。拒绝覆盖已有页面。页面中的音频由用户选择本机文件，核对 SHA256 后绑定，无需复制、上传原声或暴露绝对路径。刷新后可能需要重新绑定音频；意见仍按同一清单暂存。文件较大时，浏览器校验会暂时占用相应内存。

## 清单字段

| 字段 | 含义 |
|---|---|
| `episode`, `version`, `source_version` | 节目、本次审核版本、对照源版本 |
| `demo` | 真实项目为 false；演示必须为 true |
| `media[]` | 每份原音和实际审核音频的 `id`、`label`、真实 `sha256`、实际 `duration`（秒） |
| `expected_change_ids[]` | 从有效剪辑日志独立提取本次审听范围内所有改动 ID，纳入仍生效的沿用调序等结构改动 |
| `items[]` | 和完整 ID 清单相符，按用户最需要判断的改动优先排列，保留低风险改动 |

条目含 `id`、`type`（cut / pause / filler / move / intro / music / level）、`title`、`reason`、`risk`、`execution`（proposal / rendered）、`before`、`after`、可选 `junctions`。music 和 level 条目的 text 可描述处理前后的声音、选择的力度和实测结果，使用源文件和交付音频中相同内容的区间做对照。

`before` / `after` 分别含：

- `text`：实际原文和修改后的对应内容；说明稿与转写须明确区分。
- `location`：该版本的位置说明；待渲染时写待定位，不伪造秒数。
- `order`：调序项必填的段落 ID 或标题数组，包含前后邻段；删除导致时间提前不算调序。
- `clips`：试听数组，每条含 `label`、`media`、`start`、`end`（秒）。应覆盖足够语境，范围不得超出音频。

`junctions` 结构同 clips，调序时对应“新位置进入”“新位置离开”“原位置抽走后”。已渲染项目从实际文件取位置；未渲染方案禁止提供 after.clips 和 junctions 冒充成片。无音频的地方页面明确提示不能确认听感。

可运行 `scripts/make_review_demo.py /path/to/new-folder --language en` 获得完整合成 `manifest.json` 示例及页面和两份 WAV。演示生成器同时提供中文和英文的虚构说明及同一组提示音；这项演示翻译不作用于真实节目。示例的三个条目仅为测试，不是节目必须有三处修改；提示音不能用于证明自然听感。

## 意见格式与执行边界

导出包含 `schema: 1`、`fingerprint`、节目和版本名称、导出时间，以及按改动 ID 组织的 `items`：每项为 `decision` 和 `note`。decision 为 keep（接受这次修改）、restore（恢复原样）、partial（部分调整）、discuss（待讨论）或空字符串（未判断）。缺失条目同样未判断。

页面由完整清单计算 SHA256 指纹；同名版本只要清单发生变化，旧意见也不能直接导入。导入会验证指纹、ID、意见值及备注类型；替换现有意见前提示。意见中可能含私人内容，默认留在当期项目，不提交 GitHub。

AI 接收导出后先对照原清单指纹与音频版本，解释部分调整要求，将意见转为明确的剪辑计划，再在已有授权范围内执行。不同改动相互依赖（例如一个段落既调序又缩停顿）时，检查组合后的接缝和恢复范围。遇到冲突才就具体条目询问；不从“保留修改”推定其他条目也通过。

目前页面提供意见收集与交回，不自动生成新音频，也不通过点击判断声称听审完成。没有批量默认接受、远端存储或后台上传。
