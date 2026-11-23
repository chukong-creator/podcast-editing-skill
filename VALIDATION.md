# 验证记录

## 2026-11-23 · 任务入口、版本交接与声音后期

- 29 项 Python 测试通过。新测试覆盖配乐和音量审核条目、两种界面的筛选标签及相同清单的意见指纹。Skill 格式和 Markdown 本地链接均通过检查。
- 用合成音频在 Chromium 验证配乐和音量筛选、各自的前后试听和逐项选择。导出意见只包含已判断的两项，切换中文后仍可读取选项和备注。
- 用两期本地中文录音抽样复核版本交接案例。第一期的多个原声锚点出现不同时间偏移。第二期核对了移动到结尾的引文、手工稿到终稿的正文锚点，以及调平前后的同位声音。录音、完整转写和当期意见均留在节目项目。
- 这些验证覆盖版本定位、审核工具和发布包。本次沿用已完成的节目文件，未新增整期混音或真人完整听审。其他语言的整期自然度仍需真实录音验证。

## Language coverage

Updated 2026-11-13. The canonical skill is now `edit-podcast`; complete product introductions are available in [English](README.md) and [Simplified Chinese](README.zh-CN.md).

- **Workflow:** language-aware guidance separates recording, review, and show-notes languages. It requires representative transcription and editing trials for new languages, and preserves code-switching and original wording.
- **Real recordings:** editing lessons and chapter checks currently come from a Chinese-language episode. Full-episode quality in English and other languages has not been verified.
- **Text integrity:** all 28 executable tests passed. New cases preserve English, French combining accents, Japanese, Arabic, and Chinese/English mixed text during timestamp replacement and review-page generation. The review generator was exercised through its CLI under an ASCII locale; text I/O is explicitly UTF-8.
- **Interface:** English and Simplified Chinese review interfaces are available. The language choice translates controls and statuses without changing transcript content or feedback identity. Other UI translations and complete RTL layout are not implemented. Unicode preservation is not language-specific listening validation.
- **Packaging:** all 20 installed skill files match the source, including the English interface and demo catalogs. The old installation was backed up outside the active skills directory. Format validation and demo generation through the installed `edit-podcast` path passed.
- **Introductions:** both READMEs render through GitHub Markdown, retain the review screenshots, and provide working relative links and language switching. Detailed earlier evidence is recorded below in Chinese.


## 已完成

- Skill 创建器的格式校验通过：命名、前置元数据与未完成模板检查。
- 16项可执行测试通过，无跳过：重叠删除不重复扣时、局部恢复与重叠残留、保护段冲突、待审候选不执行、缺少边界证据拒绝、非法恢复 ID／采样区间／空节目拒绝。
- 文案测试覆盖仅替换时间、保留中文标点和 CRLF、并行标题变化拒绝、未核对／乱序／越界／秒级冲突拒绝。
- 使用合成 WAV 经实际 ffprobe 检查哈希与时长，确认不覆盖原稿和音频，不接受错误版本。
- 波形测试覆盖同一句在片头和正文重复出现、正文范围消歧、两个锚点之间被删内容导致偏移不一致，以及无声和非法搜索范围。
- 在本地第一期真实材料上运行时间更新脚本：15条内容更新后的全文与此前核对的最终文案逐字节一致，源音频哈希未变。实际材料与运行清单未加入仓库。
- 检查 Skill 内引用可达、安装副本内容与仓库源一致；发布时另行核对私密属性、远端提交和文件一致性。

## 不等同于已验证

- 没有在下一期新录音上验证整套 Skill 的实际协作效果。
- 没有完成新的人工全程听审，也没有通过这些测试认证任何具体剪口的主观自然度。
- 波形候选仍需正文语义和完整起句核对；`verified: false` 是工具有意保留的边界。
- 参考案例的22处精修、约14秒变化不是下一期的目标数。

复现机械测试：在仓库根目录安装 `requirements.txt`，运行 `python -m unittest discover -s tests -v`。FFmpeg/ffprobe 是外部依赖。

## 第一轮：历史审核页面截图（保留验证记录）

- 新增审核细则和当期记录模板，入口可从 Skill 与 README 直接到达；未修改三个机械脚本。
- 第一轮 README 图片是第一期内容审核 v4 本地历史页面的实际浏览器截图，尺寸 1120 × 1101。截取时选中 D01 的剪后接缝并暂停；未重绘界面，未上传页面依赖的音频。
- 在支持 Range 的本地 HTTP 服务中检查六种入口：原声上下文、实际剪后接缝、独立金句、金句至开场、恢复段原音和恢复段成片。抽查跳转值均与页面指定起点相符，偏差小于 0.1 秒。
- 检查 D01 接缝范围末尾自动停止，再次点选回到起点；末尾停止基于浏览器 `timeupdate` 事件，实测有约 0.23 秒延后，不用于采样级切点判断。
- 发现普通不支持 Range 的本地服务会导致长音频定位不正确，已将实际跳转验证加入审核细则。历史页面快速暂停未完成的播放请求时可能显示通用失败提示；截图使用播放已开始后的正常暂停状态。没有修改历史页面，也没有据此宣称所有异常交互均已通过。
- 上述是页面播放行为与文档检查，没有新增人工全程听审；截图不代表音频自然度已确认。历史页面未打包为可安装组件，反馈保存和一键撤回也未实现。


## 第二轮：逐项决策页面与金句确认

- Skill 明确要求先提供金句候选、推荐数量和顺序，再向用户确认本期选择；既有明确选择不重复询问，确认前不定稿片头。
- 新增可安装的独立 HTML 模板、清单生成器、合成演示生成器，以及数据和意见交回契约。每项剪辑和调序可选择接受、恢复、部分调整或待讨论，附备注；操作不直接修改音频。
- 24 项 Python 测试全部通过：原有 16 项及新增 8 项。新增覆盖完整 ID 清单漏项、调序前后顺序缺失、未渲染方案冒充成片、越界试听、版本指纹、脚本内容转义、真实合成音频哈希及不覆盖旧演示。
- 实际 Chromium 页面验证：两项意见独立记录、第三项仍待判断；刷新恢复选择与备注；导出 JSON 与选择一致；撤销判断、同版导入恢复和跨版本导入拒绝；待判断筛选正确。
- 本机音频错误哈希被拒绝；匹配文件可播放指定片段，范围末尾停止，再次重听回到起点。另行直接打开本机 HTML，核对音频并播放成功，无需 HTTP 服务。
- 安装副本的 17 个文件与仓库源一致，实际调用安装路径的生成器，输出与仓库生成页面逐字节一致。
- 桌面截图为实际可操作页面；390 像素宽度没有横向溢出，逐项选择可操作。README 两张新版截图使用合成示例，明确不对应真实节目。
- 文件和媒体范围校验、浏览器操作及合成提示音不等于真人听感验收；未对整期真实录音重新渲染，也未验证新页面在其他浏览器或超大文件上的表现。


## 第三轮：英文审核界面与截图

- 英文界面与中文版共用审核数据和版本指纹；生成时选择 `--language en` 或 `--language zh-CN`，不自动翻译节目原文。
- 28 项测试通过。新增验证中英文界面保持原文、版本指纹和审核数据一致；英文演示保持原始音频哈希、剪辑 ID 和试听区间一致。
- 实际 Chromium 验证：逐项选择与备注、刷新恢复、待判断筛选、意见导出；错误音频版本的英文提示、正确文件验证、指定片段跳转、末尾停止和重听。
- 390 像素宽度无横向溢出，决策按钮可操作；打开同一清单的中文版后，英文界面中保存的选择与备注仍然保留。
- 英文 README 使用真实页面截图 `review-decisions.en.png` 和 `review-order.en.png`，尺寸均为 1440 × 1500；中文版保留中文截图。截图中的英文示例与审核备注均明确为演示，不含真实节目音频。
- 验证使用本地 HTTP 预览和合成提示音，证明页面交互与打包可用，不代表英文整期录音的听感已经验证。
