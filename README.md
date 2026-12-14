# 🎬 SoulNexus Video Skills

刷到一条喜欢的视频，想用自己的角色、产品或故事做一条同款？大家好，我是 **解忧造物CEO**。我们做 SoulNexus 时，把找参考、拆镜头、写提示词、出片和发抖音的流程一段段跑过。这个仓库把其中能复用的步骤整理成 Agent Skills，让你拿着自己的素材就能开始。

## 🌐 我自己的模型中转站

**直接访问 [https://api.soulnexus.top](https://api.soulnexus.top)**

这是我自己搭的 **SoulLine 中转站**。做图、做视频要接模型时，可以在这里查看可用模型和 API 文档。

## 把重复的步骤交给 Agent

![压压在工作台上把视频素材和 Skill 装配成可交付的结果](assets/illustrations/01-project.webp)

你提供本地素材，Agent 读取 `SKILL.md`，按约定处理素材和交付。比如做双语字幕时，Agent 负责校对、翻译和写文案，批量脚本负责按时间轴导出和检查格式。你可以在 Codex、Claude Code 或 Antigravity 里直接让 Agent 读取仓库里的 Skill。使用 Grok、Muse 等客户端时，也可把 Skill 交给它阅读，再在有终端的环境里执行脚本。

## 现在就能用 · 中英字幕与抖音发布包

![压压把原视频和英文字幕处理为三种 SRT、竖版成片和抖音文案](assets/illustrations/02-subtitles.webp)

给它一条视频，或给它一整批视频和英文 VTT。Agent 会校对英文并翻成自然的中文。每条交付三份可编辑的 SRT（双语、中文、英文）、可选的 **1080 × 1920 双语成片**，以及标题、封面字、正文、话题和置顶评论。抖音标题最多 **20 字**，数字、字母、标点和空格也计入。

1. 在 Agent 中打开这个仓库，告诉它素材目录。也可以提供其他带时间码的转写。
2. 提交下面这段指令。Agent 会根据 [批处理清单格式](skills/bilingual-douyin-subtitles/references/manifest.md) 准备输入。
3. 用 Python 3.9+ 导出，成片还需要 FFmpeg、ffprobe 和中文字体。

> 读取 `skills/bilingual-douyin-subtitles/SKILL.md`。给我指定目录里的视频做中英双语字幕，输出三份 SRT、抖音竖版成片和发布文案。标题最多 20 字。

```bash
python skills/bilingual-douyin-subtitles/scripts/package_clips.py manifest.json output --render
```

[查看字幕 Skill](skills/bilingual-douyin-subtitles/SKILL.md)

## 从参考片到成片

![压压先看参考片的镜头，再核对原创故事的分镜，确认后交给模型制作](assets/illustrations/03-production.webp)

我们想把这条生产链继续拆成可以单独使用的 Skills。先从参考片读出开场、节奏和镜头，再用自己的角色或产品写原创脚本、做分镜、准备模型提示词，最后用已开放的字幕 Skill 做本地化和发布包。**参考拆解、脚本分镜、提示词与模型选择**属于后续开放的模块。

想在网页上管理素材和制作视频，可以使用 [SoulNexus 在线画布](https://soulnexus.top)。需要调用生图或视频模型时，可以去 [SoulLine 模型中转站](https://api.soulnexus.top) 查看当前可用的模型和接口。

## 💬 进群一起做视频

欢迎来晒成片、交流 Agent 工作流，或者告诉我们你想拆哪类视频。

- **QQ 交流群**　`1124734613`，可用 QQ 扫描下方二维码。
- **微信交流群**　关注公众号 **「解忧造物CEO」**，后台留言 **「进群」**。

<a href="assets/qq-group.jpg"><img src="assets/qq-group.jpg" width="280" alt="QQ群 1124734613 入群二维码"></a>

## ❤️ 参与贡献

用得顺手可以点个 Star。欢迎用 Issue 分享想做的视频类型、遇到的问题和复现步骤，也欢迎用 PR 补充能实际跑通的工作流。

文中的压压配图采用了 Ian Xiaohei Illustrations 的手绘讲解方法。[配图方法与署名](skills/yaya-skill-illustrations/SKILL.md) · [上游许可](skills/yaya-skill-illustrations/NOTICE.md)
## 许可证

本项目采用 [MIT 许可证](LICENSE)。压压配图 Skill 保留了 Ian Xiaohei Illustrations 的[上游版权与 MIT 许可](skills/yaya-skill-illustrations/LICENSE)。
