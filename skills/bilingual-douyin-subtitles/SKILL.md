---
name: bilingual-douyin-subtitles
description: Turn existing videos and English VTT captions into Chinese-English SRT subtitles, vertical Douyin exports, and per-video posting copy. Use for Chinese localization of clips or batch subtitle and Douyin packaging.
---

# 短视频双语字幕与抖音发布包

1. 枚举用户指定目录的视频。已有发布包时，用文案里的原素材文件名或清单判断已处理项，优先处理新增文件。按完整文件名配对 `.eng-US.vtt`、其他明确的英文 VTT 或用户给的字幕。相似剧情的不同剪辑各用各自的时间轴和台词。
2. 抽查画幅、音轨、首尾和有疑问的台词位置。有英文 VTT 时以它为底稿，结合原声或画面文字修正明显错词、人名和金额。选用当前环境可用的带时间码转写工具处理缺少底稿的文件，统一整理成 VTT。只能参考字幕和画面时，在交付中说明范围。背景歌、环境音和不清楚的台词按证据标注，避免补写剧情。
3. 按字幕段翻成简短、自然的简体中文，保持称谓一致。两人同句时用破折号区分说话人。孤立词若需并回上下句，先在工作副本调整英文 VTT 时间轴。来源为动画或虚构短剧时，文案按剧情写。使用有权处理和公开的素材。
4. 为每条写标题、封面字、正文、话题和置顶评论。抖音标题最多 20 个字符，数字、字母、空格和标点均计入。标题给出冲突，封面字适合扫读，正文保留反转，置顶评论围绕片段细节。
5. 为每条交付双语、中文、英文 SRT。按需导出 1080 × 1920 MP4，保留原声和原画面比例。方形片可留出下方字幕区。竖版片先看现有字幕、水印和画面主体的位置，再定字幕高度。上传前抽查一条方形、一条竖版及最长字幕段，核对画幅、帧率、音轨、时长、字幕时间和标题长度。

## 批处理

用 [清单格式](references/manifest.md) 准备资料，再运行 `python scripts/package_clips.py manifest.json output --render`。省略 `--render` 可只导出字幕和文案。脚本依赖 Python 3.9+，渲染另需带 libass 和 libx264 的 FFmpeg、ffprobe，以及系统可用的中文字体。脚本负责排版和导出，台词校对、翻译与文案由执行 Skill 的 Agent 完成。

可加载 Agent Skills 的客户端可放入相应的技能目录。其他 Agent 直接读取本文件和清单说明，再通过其终端运行同一脚本。每次发帖由当次授权决定。
