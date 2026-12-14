# 🎬 SoulNexus Video Skills

刷到一条喜欢的视频，想用自己的角色、产品或故事做一条同款？大家好，我是 **解忧造物CEO**。我们在做 SoulNexus 时，把找参考、拆镜头、写提示词、出片和发抖音的流程一段段跑过。现在开始把这些做法整理成可带走的 **Agent Skills**。

## 现在可以用什么

| Skill | 输入 | 交付 |
| --- | --- | --- |
| [中英字幕与抖音发布包](skills/bilingual-douyin-subtitles/SKILL.md) | 一条视频或一批视频，附英文 VTT 或带时间码的转写 | 中英双语 SRT、中文 SRT、英文 SRT、可选 1080 × 1920 成片，以及标题、封面字、正文、话题和置顶评论 |

抖音标题最多 **20 字**，数字、字母、标点和空格都计入。批量脚本会检查标题长度和字幕时间轴。之后会陆续补上参考视频拆解、脚本到分镜、镜头提示词与模型选择。用参考片研究叙事、构图和节奏，再用自己的素材出片。

## 用自己的 Agent 跑一遍

1. 把这个仓库打开为工作目录，把视频和字幕放在本地。
2. 在 **Codex、Claude Code、Antigravity（反重力）** 或其他可以读取项目文件并运行命令的 Agent 里，直接给它下面这段指令。**Grok / Muse** 等客户端可先加载 `SKILL.md` 的内容，导出需要有 Python 和 FFmpeg 的终端。
3. Agent 准备好 [批处理清单](skills/bilingual-douyin-subtitles/references/manifest.md) 后，用 Python 3.9+ 运行导出。需要竖版 MP4 时带上 `--render`，系统需装有 FFmpeg、ffprobe 和中文字体。

> 读取 `skills/bilingual-douyin-subtitles/SKILL.md`。处理我指定目录里的视频，校对英文、翻译简体中文，输出三份 SRT、抖音竖版 MP4 和发布文案。标题最多 20 字。

```bash
python skills/bilingual-douyin-subtitles/scripts/package_clips.py manifest.json output --render
```

## 🌐 在线体验

想在网页上做图、做视频或管理参考素材，可以用 SoulNexus 的在线画布和模型中转站。需要调用生图或视频模型时，先核对 SoulLine 当时可用的模型和接口。[打开 SoulNexus](https://soulnexus.top)

## 💬 进群一起做视频

欢迎来晒成片、交流 Agent 工作流，或者告诉我们你想拆哪类视频。

- **QQ 交流群**　`1124734613`，可用 QQ 扫描下方二维码。
- **微信交流群**　关注公众号 **「解忧造物CEO」**，后台留言 **「进群」**。

<a href="assets/qq-group.jpg"><img src="assets/qq-group.jpg" width="280" alt="QQ群 1124734613 入群二维码"></a>

## ❤️ 参与贡献

用得顺手可以点个 Star。欢迎用 Issue 分享想做的视频类型、遇到的问题和复现步骤，也欢迎用 PR 补充能实际跑通的工作流。
