<p align="center">
  <img src="docs/logo.png" alt="Cat Story Director Logo" width="640" />
</p>

<p align="center">
  <strong>One Idea. One Skill. A Complete Cat Story.</strong><br/>
  面向 <strong>Google Antigravity</strong> 的原创开源 AI 猫咪短剧导演 Skill。
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-amber.svg?style=flat-square" alt="MIT License"/></a>
  <img src="https://img.shields.io/badge/Platform-Google%20Antigravity-38bdf8.svg?style=flat-square" alt="Google Antigravity"/>
  <img src="https://img.shields.io/badge/Python-3.10%2B%20Zero--Dep-10b981.svg?style=flat-square" alt="Python 3.10+"/>
  <img src="https://img.shields.io/badge/FFmpeg-Auto%20Edit%20%26%20ASS-fb7185.svg?style=flat-square" alt="FFmpeg"/>
  <img src="https://img.shields.io/badge/V0.6-A1--A6%20%C2%B7%20S1--S6%20%C2%B7%20N1--N5-a78bfa.svg?style=flat-square" alt="V0.6 Modules"/>
  <img src="https://img.shields.io/badge/Tests-12%2F12%20Passing-22c55e.svg?style=flat-square" alt="Tests Passing"/>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README_CN.md">简体中文</a> · <a href="#真实成片展示与画廊">真实成片</a> · <a href="#极速安装与开箱提示词">极速安装</a> · <a href="#系统架构">系统架构</a> · <a href="ROADMAP.md">开发路线图</a> · <a href="docs/file-guide.md">文件规范</a>
</p>

---

## 一句话介绍

**Cat Story Director**（`directing-cat-stories`）把你的一个主题或故事创意，直接拍成一条可直接发 TikTok、YouTube Shorts、Instagram Reels、抖音与视频号的完整 AI 猫咪短剧（默认 `9:16` 竖屏 `1080×1920`，支持 `16:9` 横屏宽银幕 `1920×1080` 与 `24/30 FPS`）。

**零额外 API Key · 零 `pip install` · 3 道交互式导演确认关卡 · 三维自由混搭（`6×6×5 = 180` 种组合 · 5 大核心叙事模式全部集齐）· Flow 原生音效 / 英文旁白 / 多角色对白 / 混合叙事 / 纯无声 ASMR 视觉叙事 / 自由接入外部配音 · `9:16` & `16:9 @ 24/30 FPS` · 可选全片配乐 · 中英双语或 0 字幕全球通用母版一键导出。**

---

## 真实成片展示与画廊

<table>
  <tr>
    <td width="290" align="center" valign="top">
      <img src="docs/demo_preview.gif" alt="首发演示案例 5 秒高潮预览动图" width="260" /><br/>
      <sub><b>首发实测成片节选（5.4s 循环预览）</b><br/>《猫爸爸离开妻儿，多年后却重新找上门》</sub>
    </td>
    <td valign="top">
      <h3>V0.1 首发真实成片实测数据</h3>
      <p>以下全部素材均由本 Skill 真实跑通生成（无占位图、无虚构指标），复现剧本与分镜见 <a href="examples/he-left-his-family/"><code>examples/he-left-his-family/</code></a>：</p>
      <ul>
        <li><b>加载组合</b>：<code>A1</code> 超写实拟人猫咪 + <code>S1</code> 家庭情感反转 + <code>N1</code> 弱对白视觉叙事</li>
        <li><b>角色与分镜图</b>：内置 Nano Banana 生成 4 张锁定角色定妆图（含跨越 16 年保留左耳 V 形小缺口的儿子跨龄档案）+ 8 张 <code>9:16</code> 分镜起始帧</li>
        <li><b>原生音视频</b>：Google Flow <code>Veo 3.1 - Lite</code>（<code>720p</code> · <code>x1</code>）生成全部 8 条 48kHz 立体声原生音视频（7×6s + 高潮 8s，<b>累计消耗 40 Flow 点数</b>）</li>
        <li><b>全片电影配乐</b>：Google Lyria <code>60.2s</code> 纯器乐配乐，经 <code>compose_video.py</code> 自动响度平衡、淡入淡出、对白窗口压低 <code>0.55×</code> 混音（实测 <code>-21.9 dB</code> 均值 / <code>-0.5 dB</code> 峰值无破音）</li>
        <li><b>最终交付</b>：<code>50.2 秒</code> <code>1080×1920 @ 30 FPS</code> 双语字幕成片 + 无字幕纯净母带 + 独立 SRT/ASS + 封面图 + 发布文案包 + 离线 HTML 分镜工作台</li>
      </ul>
    </td>
  </tr>
</table>

### 角色一致性 & 双语字幕效果墙（真实输出截图）

<p align="center">
  <img src="docs/demo_showcase.jpg" alt="角色定妆参考图与双语字幕成片展示墙" width="100%" />
</p>
<p align="center"><sub>上排：4 张 Nano Banana 角色定妆参考图（猫妈 · 6 岁小猫 · 22 岁儿子 · 猫爸） ｜ 下排：最终成片真实帧与烧录的中英文双语字幕</sub></p>

---

<table>
  <tr>
    <td width="290" align="center" valign="top">
      <img src="docs/demo_v02_preview.gif" alt="V0.2 黏土搞笑短剧 5.45 秒预览动图" width="260" /><br/>
      <sub><b>V0.2 实测成片节选（5.45s 循环预览）</b><br/>《米其林大厨的第一碗泡面》</sub>
    </td>
    <td valign="top">
      <h3>V0.2 真实成片实测数据（黏土定格 + 搞笑日常 + 英文旁白）</h3>
      <p>第二条全链路实测短剧，完整验证 V0.2 新增的三大模块与英文纪录片反差旁白，复现剧本与分镜见 <a href="examples/chef-orange-noodles/"><code>examples/chef-orange-noodles/</code></a>：</p>
      <ul>
        <li><b>加载组合</b>：<code>A2</code> 手工定格黏土动画 + <code>S2</code> 搞笑日常 + <code>N2</code> 旁白解说叙事（默认英文旁白）</li>
        <li><b>黏土偶档案与分镜</b>：内置 Nano Banana 生成 2 套锁定黏土状态定妆图（整洁厨神状态 + 炸锅烟灰 &amp; 挂面状态，严格锁定右耳奶油色缺口与手工指纹泥塑质感）+ 7 张 <code>9:16</code> 微缩厨房定格分镜帧</li>
        <li><b>英文旁白音视频</b>：Google Flow <code>Veo 3.1 - Lite</code>（<code>720p</code> · <code>6s</code> · <code>x1</code>）一次跑通全部 7 条 48kHz 立体声英文旁白片段（<b>累计消耗 35 Flow 点数</b>，7/7 首遍零报错，逐镜实听核对 100% 逐词贴合字幕且无多余自带配乐）</li>
        <li><b>全片喜剧配乐</b>：Google Lyria <code>59.8s</code> 轻快纯器乐喜剧配乐（<i>The Copper Pot Shuffle</i>），经 <code>compose_video.py</code> 自动响度平衡、淡入淡出、旁白窗口压低 <code>0.55×</code> 混音（实测 <code>-19.9 dB</code> 均值 / <code>-0.9 dB</code> 峰值无破音）</li>
        <li><b>最终交付</b>：<code>42.1 秒</code> <code>1080×1920 @ 30 FPS</code> 双语字幕成片 + 无字幕纯净母带 + 独立 SRT/ASS + 封面图 + 发布文案包 + 离线 HTML 分镜工作台（含可对接任意配音工具的 <code>prompts/narration_manifest.json</code>）</li>
      </ul>
    </td>
  </tr>
</table>

### V0.2 黏土角色状态一致性 & 英文旁白双语字幕展示墙

<p align="center">
  <img src="docs/demo_v02_showcase.jpg" alt="V0.2 黏土角色状态与双语字幕成片展示墙" width="100%" />
</p>
<p align="center"><sub>上排：2 张 Nano Banana 锁定黏土状态参考图（整洁厨神 · 炸锅烟灰挂面）+ 2 张分镜起始帧 ｜ 下排：V0.2 最终成片真实帧与烧录的中英文双语字幕</sub></p>

---

<table>
  <tr>
    <td width="380" align="center" valign="top">
      <img src="docs/demo_v03_preview.gif" alt="V0.3 治愈手绘 16:9 职场短剧 5.45 秒预览动图" width="360" /><br/>
      <sub><b>V0.3 实测成片节选（16:9 横屏 · 24 FPS · 5.45s 循环）</b><br/>《六点准时下班的实习猫》</sub>
    </td>
    <td valign="top">
      <h3>V0.3 真实成片实测数据（治愈手绘 + 职场故事 + 多角色英文对白 · 16:9 电影感）</h3>
      <p>第三条全链路实测短片，首次在 <code>16:9</code> 宽银幕 <code>24 FPS</code> 电影规格下跑通 V0.3 新增三大模块与三角色正反打对手戏，复现剧本与分镜见 <a href="examples/logged-off-at-six/"><code>examples/logged-off-at-six/</code></a>：</p>
      <ul>
        <li><b>加载组合</b>：<code>A3</code> 治愈系手绘绘本 + <code>S3</code> 职场故事 + <code>N3</code> 角色对白叙事（默认多角色英文对白）</li>
        <li><b>水彩角色与横屏分镜</b>：内置 Nano Banana 生成 3 张锁定水彩定妆图（实习生小咪 · 帕西总监 · 克拉拉总裁，各自绑定专属声线档案）+ 7 张 <code>16:9</code> 手绘分镜帧（含次日熬夜挂黑眼圈歪领带与三猫同框大结局）</li>
        <li><b>多角色英文对手戏</b>：Google Flow <code>Veo 3.1 - Lite</code>（<code>16:9</code> · <code>720p</code> · <code>6s</code> · <code>x1</code>）渲染全部 7 条 48kHz 立体声对白片段（<b>累计消耗 35 Flow 点数</b>，逐镜实听核对 7/7 100% 逐词贴合字幕、3 位角色声线清晰分离且全程无 3D 飘移）</li>
        <li><b>治愈微爵士配乐与转场</b>：Google Lyria <code>60.1s</code> 纯器乐微爵士（<i>Notebook Sketches</i>），经 <code>compose_video.py</code> 自动跨夜 <code>soft_dip</code> 转场、响度平衡与对白闪避混音（实测 <code>-20.0 dB</code> 均值 / <code>-0.8 dB</code> 峰值无破音）</li>
        <li><b>最终交付</b>：<code>42.1 秒</code> <code>1920×1080 @ 24 FPS</code> 双语字幕成片 + 无字幕纯净母带 + 独立 SRT/ASS + 封面图 + 发布文案包 + 离线 HTML 工作台（含多角色自定义配音清单 <code>prompts/dialogue_manifest.json</code>）</li>
      </ul>
    </td>
  </tr>
</table>

### V0.3 治愈水彩三角色一致性 & `16:9` 对白双语字幕展示墙

<p align="center">
  <img src="docs/demo_v03_showcase.jpg" alt="V0.3 治愈水彩角色定妆与 16:9 双语字幕成片展示墙" width="100%" />
</p>
<p align="center"><sub>上排：3 张 Nano Banana 水彩定妆参考图（实习生小咪 · 帕西总监 · 克拉拉总裁） ｜ 下排：V0.3 真实 <code>16:9 @ 24 FPS</code> 成片帧与烧录的中英文双语字幕</sub></p>

---

<table>
  <tr>
    <td width="290" align="center" valign="top">
      <img src="docs/demo_v04_preview.gif" alt="V0.4 复古 16-bit 像素圣诞短剧 5.4 秒预览动图" width="260" /><br/>
      <sub><b>V0.4 实测成片节选（9:16 · 24 FPS · 5.4s 循环）</b><br/>《雪夜最后一个圣诞包裹》</sub>
    </td>
    <td valign="top">
      <h3>V0.4 真实成片实测数据（复古 16-bit 像素 + 圣诞限定 + 旁白与对白混合叙事）</h3>
      <p>第四条全链路实测短剧，验证 V0.4 新增的 16-bit 复古像素风、圣诞温情反转题材与“温情旁白 + 角色对白”混合叙事，复现剧本与分镜见 <a href="examples/christmas-pixel-parcel/"><code>examples/christmas-pixel-parcel/</code></a>：</p>
      <ul>
        <li><b>加载组合</b>：<code>A4</code> 复古 16-bit 像素动画 + <code>S4</code> 节日限定故事（圣诞节） + <code>N4</code> 混合叙事（开场/结尾英文旁白 + 高潮角色英文对白）</li>
        <li><b>16-bit 像素角色与分镜</b>：内置 Nano Banana 生成 2 张 SNES 级像素定妆图（小橘猫皮普 · 老黑猫店主亚瑟）+ 7 张 <code>9:16</code> 圣诞雪夜像素帧（<code>shot_01</code> 门外守候与 <code>shot_07</code> 窗内碰杯同款面包房首尾呼应）</li>
        <li><b>英文混合叙事音视频</b>：Google Flow <code>Veo 3.1 - Lite</code>（<code>9:16</code> · <code>720p</code> · <code>6s</code> · <code>x1</code>）一次跑通全部 7 条 48kHz 立体声片段（<b>累计消耗 35 Flow 点数</b>，7/7 首遍零报错，实听 100% 逐词贴合字幕，旁白/老店主/小橘猫三声部清晰分离且像素格无平滑飘移）</li>
        <li><b>圣诞八音盒纯器乐配乐</b>：Google Lyria <code>60.1s</code> 纯器乐配乐（<i>The Unopened Gift</i>），经 <code>compose_video.py</code> 自动响度平衡与人声闪避混音（实测 <code>-19.8 dB</code> 均值 / <code>-1.1 dB</code> 峰值无破音）</li>
        <li><b>最终交付</b>：<code>42.1 秒</code> <code>1080×1920 @ 24 FPS</code> 双语字幕成片 + 无字幕纯净母带 + 独立 SRT/ASS + 封面图 + 发布文案包 + 离线 HTML 工作台（含多声部自定义配音清单 <code>prompts/hybrid_voice_manifest.json</code>）</li>
      </ul>
    </td>
  </tr>
</table>

### V0.4 复古 16-bit 像素一致性 & 混合叙事双语字幕展示墙

<p align="center">
  <img src="docs/demo_v04_showcase.jpg" alt="V0.4 16-bit 像素角色定妆与双语字幕成片展示墙" width="100%" />
</p>
<p align="center"><sub>上排：2 张 Nano Banana 16-bit 像素定妆图（小橘猫皮普 · 老黑猫亚瑟）+ 2 张像素分镜帧 ｜ 下排：V0.4 真实成片帧与烧录的中英文双语字幕</sub></p>

---

<table>
  <tr>
    <td width="380" align="center" valign="top">
      <img src="docs/demo_v05_preview.gif" alt="V0.5 立体剪纸灯箱 16:9 无声短片 5.5 秒预览动图" width="360" /><br/>
      <sub><b>V0.5 实测成片节选（16:9 横屏 · 24 FPS · 5.5s 循环 · 0 字幕）</b><br/>《碎纸片小裁缝》</sub>
    </td>
    <td valign="top">
      <h3>V0.5 真实成片实测数据（立体剪纸灯箱 + 穷猫逆袭 + 纯无对白视觉叙事 · <code>16:9</code> 电影感）</h3>
      <p>第五条全链路实测短片，验证 V0.5 新增的多层背光立体剪纸灯箱画风、穷猫逆袭题材与纯无对白无字幕全球出海叙事（5 大核心叙事模式 <code>N1</code>–<code>N5</code> 正式全部集齐），复现剧本与分镜见 <a href="examples/scrap-paper-tailor/"><code>examples/scrap-paper-tailor/</code></a>：</p>
      <ul>
        <li><b>加载组合</b>：<code>A5</code> 立体剪纸灯箱动画 + <code>S5</code> 穷猫逆袭 + <code>N5</code> 纯无对白视觉叙事（默认 0 台词、0 字幕）</li>
        <li><b>剪纸角色与宽银幕分镜</b>：内置 Nano Banana 生成 2 张锁定多层卡纸定妆图（小裁缝吉普 · 总监布兰琪）+ 7 张满屏 <code>16:9</code> 剪纸灯箱帧（<b>9/9 首遍零返工</b>，无外白框、结局金剪刀店招零乱码文字）</li>
        <li><b>纯触感 ASMR Foley 视频</b>：Google Flow <code>Veo 3.1 - Lite</code>（<code>16:9</code> · <code>720p</code> · <code>6s</code> · <code>x1</code>）一次跑通全部 7 条 48kHz 立体声片段（<b>累计消耗 35 Flow 点数</b>，7/7 首遍零报错：画廊搓纸、雨夜关门、金属裁缝剪咔嚓剪卡纸、秀场继电器断电、黄铜开关咔哒 + 观众齐声惊叹与谢幕掌声，零意外人声与自带配乐）</li>
        <li><b>全动态剪纸交响配乐</b>：Google Lyria <code>59.95s</code> 纯器乐交响配乐（<i>The Clockmaker's Quiet Hours</i>），经 <code>compose_video.py</code> 自动 <code>soft_dip</code> 跨场转场与广播级 <code>-1.0 dB</code> 峰值限幅混音（实测 <code>-19.0 dB</code> 均值 / <code>-0.9 dB</code> 峰值 · 标准 <code>48 kHz</code> 立体声）</li>
        <li><b>最终交付</b>：<code>42.2 秒</code> <code>1920×1080 @ 24 FPS</code> 全球无障碍 0 字幕纯净母版（<code>output/final_clean.mp4</code>）+ 封面图 + 发布文案包 + 离线 HTML 工作台（含 <code>prompts/foley_cuesheet.txt</code> 与 <code>#silent</code> 无声 Foley 台）</li>
      </ul>
    </td>
  </tr>
</table>

### V0.5 立体剪纸灯箱角色一致性 & `16:9` 纯无声电影展示墙

<p align="center">
  <img src="docs/demo_v05_showcase.jpg" alt="V0.5 立体剪纸灯箱角色定妆与 16:9 纯无声成片展示墙" width="100%" />
</p>
<p align="center"><sub>上排：2 张 Nano Banana 立体剪纸灯箱定妆图（小裁缝吉普 · 总监布兰琪）+ 午夜星光大衣工艺帧 ｜ 下排：V0.5 真实 <code>16:9 @ 24 FPS</code> 0 字幕纯无声电影成片帧</sub></p>

---

<table>
  <tr>
    <td width="380" align="center" valign="top">
      <img src="docs/demo_v06_preview.gif" alt="V0.6 中式水墨国风 16:9 悬疑反转短片 5.6 秒预览动图" width="360" /><br/>
      <sub><b>V0.6 实测成片节选（16:9 横屏 · 24 FPS · 5.6s 循环 · 暖金双语字幕）</b><br/>《雨夜朱砂印》</sub>
    </td>
    <td valign="top">
      <h3>V0.6 真实成片实测数据（中式水墨国风 + 悬疑反转 + 角色对白 · <code>16:9</code> 国风悬疑）</h3>
      <p>第六条全链路实测短片，验证 V0.6 新增的上美影宣纸写意水墨画风与“首镜埋线索 + 结尾双反转”悬疑题材，并跨模块复用 <code>N3</code> 多角色英文正反打对白，复现剧本与分镜见 <a href="examples/vermilion-seal/"><code>examples/vermilion-seal/</code></a>：</p>
      <ul>
        <li><b>加载组合</b>：<code>A6</code> 中式水墨国风（宣纸写意水墨） + <code>S6</code> 悬疑反转 + <code>N3</code> 角色对白叙事（双主角英文对手戏 + <code>warm_gold</code> 暖金双语字幕）</li>
        <li><b>宣纸角色与伏笔连续性</b>：内置 Nano Banana 生成 2 张锁定水墨定妆图（墨捕头 · 青先生）+ 7 张满屏 <code>16:9</code> 雨夜墨阁帧（<b>9/9 视觉零返工</b>，首镜埋下左外趾缺口朱砂爪印、第 5 镜微距 1:1 印证墨捕头断爪与袖底朱砂、梅花折扇与结局龙云纹金牌零乱码字）</li>
        <li><b>双角色英文悬疑对峙</b>：Google Flow <code>Veo 3.1 - Lite</code>（<code>16:9</code> · <code>720p</code> · <code>6s</code> · <code>x1</code>）渲染全部 7 条 48kHz 立体声对白片段（<b>累计消耗 40 Flow 点数</b>，仅 <code>shot_06</code> 去省略号干净重出 1 次；逐镜实听核对 7/7 100% 逐词贴合字幕，墨捕头深沉英伦男中音与青先生温润男高音清晰分离且纯 2D 水墨零 3D 飘移）</li>
        <li><b>古琴箫笛悬疑配乐</b>：Google Lyria <code>60.05s</code> 纯器乐古风悬疑配乐（<i>Bamboo and Bitter Ink</i>），经 <code>compose_video.py</code> 自动对白 <code>0.55×</code> 闪避与广播级 <code>-1.0 dB</code> 峰值限幅混音（实测 <code>-19.1 dB</code> 均值 / <code>-0.9 dB</code> 峰值 · 标准 <code>48 kHz</code> 立体声）</li>
        <li><b>最终交付</b>：<code>42.2 秒</code> <code>1920×1080 @ 24 FPS</code> 暖金双语字幕主成片 + 无字幕纯净母带 + 独立 SRT/ASS + 封面图 + 发布文案包 + 离线 HTML 工作台（含多角色自定义配音清单 <code>prompts/dialogue_manifest.json</code>）</li>
      </ul>
    </td>
  </tr>
</table>

### V0.6 中式水墨角色一致性 & `16:9` 悬疑暖金双语字幕展示墙

<p align="center">
  <img src="docs/demo_v06_showcase.jpg" alt="V0.6 中式水墨角色定妆与 16:9 暖金双语字幕成片展示墙" width="100%" />
</p>
<p align="center"><sub>上排：2 张 Nano Banana 上美影写意水墨定妆图（墨捕头 · 青先生）+ 断爪朱砂微距铁证 ｜ 下排：V0.6 真实 <code>16:9 @ 24 FPS</code> 成片帧与烧录的 <code>warm_gold</code> 暖金中英双语字幕</sub></p>

### 风格与模块画廊（V0.6 · 支持 `6 × 6 × 5 = 180` 种自由混搭）

> 本项目坚持**“每上线一个新模块，实测跑通一条真实短剧再点亮一张卡片”**，不提前画饼剧透。三大维度彼此完全解耦，`A1`–`A6`、`S1`–`S6`、`N1`–`N5`（5 大核心叙事模式已全部完备）可自由交叉组合为 **180 种可用玩法**（例如 `A6 + S1 + N5` 纯无声中式水墨亲情剧，或 `A4 + S6 + N4` 16-bit 像素悬疑探案剧）。

| 模块组合 | 视觉风格 | 故事类型 | 叙事方式 | 状态 | 实测案例 |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **`A1 + S1 + N1`** | `A1` 电影级超写实拟人猫咪 | `S1` 家庭情感与反转 | `N1` 弱对白视觉叙事 | **V0.1 已验证** | [examples/he-left-his-family/](examples/he-left-his-family/) |
| **`A2 + S2 + N2`** | `A2` 手工定格黏土动画 | `S2` 搞笑日常 | `N2` 旁白解说叙事（默认英文 + 自由接配音） | **V0.2 已验证** | [examples/chef-orange-noodles/](examples/chef-orange-noodles/) |
| **`A3 + S3 + N3`** | `A3` 治愈系手绘绘本 | `S3` 职场故事 | `N3` 角色对白叙事（多角色英文 + BYO 多声线配音） | **V0.3 已验证** | [examples/logged-off-at-six/](examples/logged-off-at-six/) |
| **`A4 + S4 + N4`** | `A4` 复古 16-bit 像素动画 | `S4` 节日限定故事（圣诞节） | `N4` 混合叙事（旁白 + 对白 + BYO 多声部配音） | **V0.4 已验证** | [examples/christmas-pixel-parcel/](examples/christmas-pixel-parcel/) |
| **`A5 + S5 + N5`** | `A5` 立体剪纸灯箱动画 | `S5` 穷猫逆袭 | `N5` 纯无对白视觉叙事（0 台词 · ASMR Foley · 0 字幕母版） | **V0.5 已验证** | [examples/scrap-paper-tailor/](examples/scrap-paper-tailor/) |
| **`A6 + S6 + N3`** | `A6` 中式水墨国风（宣纸写意） | `S6` 悬疑反转 | `N3` 角色对白叙事（双主角探案对峙 + 暖金双语字幕） | **V0.6 已验证** | [examples/vermilion-seal/](examples/vermilion-seal/) |
| *交叉混搭组合* | `A1` / `A2` / `A3` / `A4` / `A5` / `A6` | `S1` / `S2` / `S3` / `S4` / `S5` / `S6` | `N1` / `N2` / `N3` / `N4` / `N5` | **已支持（180 种组合）** | 立项第 1 关自由指定 |
| *后续新模块* | *通过 `styles/registry.json` 扩展* | *通过 `stories/registry.json` 扩展* | *通过 `narratives/registry.json` 扩展* | *随版本陆续点亮* | *每发布一个新增真实预览* |

---

## 极速安装与开箱提示词

### 方式一：一行命令安装（支持 `skills.sh` / Agent Skill 生态）

```bash
npx skills add ht426/cat-story-director --skill directing-cat-stories
```

### 方式二：直接用 Google Antigravity 打开仓库（推荐）

```bash
git clone https://github.com/ht426/cat-story-director.git
```

直接用 **Google Antigravity** 打开克隆后的文件夹，`.agents/skills.json` 会自动识别并加载 `skills/directing-cat-stories/SKILL.md`（也可手动将该文件夹复制到全局 `~/.gemini/config/skills/directing-cat-stories/`）。

### 开箱即用 Starter Prompts（直接复制发给 Antigravity）

```text
# 1. 制作一条 60 秒竖屏催泪家庭反转猫咪短剧（默认推荐）
帮我制作一个猫妈妈独自抚养孩子、多年后迎来感人反转的 60 秒竖屏猫咪短剧。

# 2. 制作一条 16:9 横屏、24 FPS 电影感、无对白全球出海短剧
制作一个 16:9 横屏、24 FPS、纯无对白（零口型风险）、暖金双语字幕的猫咪家庭情感短剧，约 45 秒。

# 3. 制作一条 V0.2 手工黏土搞笑日常 + 英文一本正经旁白短剧
帮我用黏土动画风格（A2）拍一条 45 秒搞笑日常（S2）猫咪短剧，配英文纪录片反差旁白（N2）：一只自封米其林大厨的橘猫，像做顶级法餐一样一本正经煮泡面结果炸锅。

# 4. 制作一条 V0.3 16:9 24 FPS 治愈系手绘绘本职场反内卷 + 多角色英文对白短片
帮我用治愈系手绘绘本风格（A3）拍一条 16:9 横屏 24 FPS 的 42 秒职场故事（S3），配多角色英文对白（N3）：一只每天六点准时合电脑下班的实习猫，面对内卷总监的嘲讽从容反转。

# 5. 制作一条 V0.4 复古 16-bit 像素风圣诞温情 + 英文旁白与对白混合叙事短剧
帮我用复古 16-bit 像素动画（A4）拍一条 9:16 竖屏 24 FPS 的 42 秒圣诞温情故事（S4），用英文旁白加角色对白混合叙事（N4）：平安夜小橘猫冒雪归还冷面老黑猫面包房店主遗失的铜钥匙，最终被收留共度圣诞。

# 6. 制作一条 V0.5 16:9 24 FPS 立体剪纸灯箱穷猫逆袭 + 纯无对白视觉叙事全球短片
帮我用立体剪纸灯箱动画（A5）拍一条 16:9 横屏 24 FPS 的 42 秒穷猫逆袭短片（S5），采用纯无对白视觉叙事（N5，0 台词 0 字幕 + 剪纸 ASMR Foley + 交响配乐）：补丁小黑猫裁缝被高傲白波斯总监扫稿进雨夜垃圾桶，连夜剪出镂空星光大衣，在秀场大停电时点亮整条夜街逆袭全场。

# 7. 制作一条 V0.6 16:9 24 FPS 中式水墨国风密室悬疑反转 + 角色英文对白短片
帮我用中式水墨国风（A6）拍一条 16:9 横屏 24 FPS 的 42 秒悬疑反转短片（S6），搭配双主角英文对白（N3）与暖金双语字幕：雨夜古阁玉玺失窃，玄猫捕头指认白衣书生青袖沾朱砂，书生反指桌上半枚断爪朱砂印直指捕头左手，最终亮出暗访金牌反转收网。

# 8. 断点续作 / 单镜头返工 / 0 成本改字幕 / 接入自己的配音音轨
继续上次没完成的猫咪短剧项目 / 只重新生成第 5 个镜头保持角色不变 / 把字幕改成仅中文暖金样式重新导出 / 把我自己配好的 audio/narration.mp3 或 audio/vo_shot_XX.wav 混进成片。
```

---

## 系统架构

### 四层连接架构图

<p align="center">
  <img src="docs/architecture_cn.jpg" alt="Cat Story Director 系统架构图" width="100%" />
</p>

### 四层核心设计拆解

1. **第 01 层 · 导演调度层（`SKILL.md` + 10 份按需手册）**
   - 接到自然语言创意后，按 3 道交互式导演确认关卡与用户拍板再消耗生成额度；10 份制作手册按阶段按需加载，保持上下文清爽。
   - 提示词按当前画幅、镜头复杂度与目标模型**动态自适应生成**，不套死板固定文案。
2. **第 02 层 · 三大独立扩展库（`styles/`、`stories/`、`narratives/`）**
   - 视觉风格、故事类型、叙事方式彼此完全解耦，通过各自 `registry.json` 加载校验；后续新增任何模块均无需重写核心 Skill 或脚本。
3. **第 03 层 · AI 创作与工作台层**
   - Antigravity 内置生图（Nano Banana）负责角色定妆与自适应分镜帧；离线本地 `storyboard.html` 工作台统一管理进度、视频/BGM 预览与一键复制；Google Flow 生成原生音视频，并支持三档零门槛全片纯器乐 BGM。
4. **第 04 层 · 自动剪辑与交付层（12 个零依赖 Python 脚本 + FFmpeg）**
   - 无需 `pip install`，自动完成原生音轨体检、智能裁剪、转场、响度平衡、BGM 淡入淡出与对白压低、多模式 ASS 字幕烧录、5 关质检与单镜头返工闭环。

### 3 道导演确认关卡与动态可选方案

所有动态参数均有推荐默认值（新手一路确认即可，进阶创作者可自由组合），并由底层 Python/FFmpeg 脚本真实执行：

| 确认关卡 | 可动态选择的项目 | 可选范围（推荐默认值在前） |
| :--- | :--- | :--- |
| **第 1 关：立项规格** | 风格 / 题材 / 叙事模块 | 视觉 `A1`–`A6`（超写实/黏土/手绘/16-bit 像素/立体剪纸/中式水墨）；题材 `S1`–`S6`（家庭/搞笑/职场/节日/穷猫逆袭/悬疑反转）；叙事 `N1`–`N5`（弱对白/旁白/对白/混合/纯无声）— **共 180 种组合** |
| **第 1 关：立项规格** | 画面比例 & 帧率 | `9:16` 竖屏（`1080×1920`） / `16:9` 横屏（`1920×1080`）；`30 FPS` / `24 FPS` 电影感 |
| **第 1 关：立项规格** | 目标时长与节奏 | `55–60s`（8–10 镜） / `42–45s`（6–7 镜） / `30s`（4–5 镜） / 自定义秒数 |
| **第 1 关：立项规格** | 对白与旁白配音方式 | `N1`：`sparse`/`silent`；`N2`：英文旁白（`narration_manifest.json`）；`N3`：多角色英文对白（`dialogue_manifest.json`）；`N4`：英文旁白+对白混合（`hybrid_voice_manifest.json`）；`N5`：**纯无对白视觉叙事**（0 台词、触感 Foley `prompts/foley_cuesheet.txt`、自动默认 `subtitle_mode = "none"`） |
| **第 1 关：立项规格** | 字幕语种 & 视觉样式 | `bilingual` 中英双语 / `zh` 仅中文 / `en` 仅英文 / `none` 无字幕；样式预设 `cinema` 经典白 / `warm_gold` 暖金 / `compact` 精致小号 |
| **第 1 关：立项规格** | 全片配乐 BGM 方案 | 纯 Flow 原生音效（发平台再套热门曲） / 加全片纯器乐 BGM（自动淡入淡出 + 对白压低） |
| **第 2 关：剧本方向** | 情绪基调与反转走向 | 启动宽泛主题时提供 2–3 个不同反转/结局方向，拍板后定稿剧本与角色档案 |
| **第 3 关：出片与后期** | Google Flow 出片方式 | `manual` 手动工作台模式（100% 稳定） / `browser` 批量上传混合辅助模式 |
| **第 3 关：出片与后期** | 镜头转场风格 | `hard_cut` 自然硬切 / `soft_dip` 跨场景/跨时间节点柔和黑场淡入淡出 |
| **第 3 关：出片与后期** | 视频封面方案 | `extract_frame` 成片自动抽帧（0 成本） / `ai_poster` 内置生图精绘电影海报 |

### 仓库目录结构

```text
cat-story-director/
├── .agents/skills.json                 # Antigravity Skill 自动发现清单
├── README.md / README_CN.md            # 中英文开源主页说明
├── ROADMAP.md / CHANGELOG.md / LICENSE # 路线图、更新日志与 MIT 协议
├── docs/                               # Logo、3D 架构图、演示动图/展示墙、架构文档与文件规范
├── examples/
│   ├── he-left-his-family/             # V0.1 实测演示配置 (A1 + S1 + N1，9:16 30fps)
│   ├── chef-orange-noodles/            # V0.2 实测演示配置 (A2 + S2 + N2，9:16 30fps)
│   ├── logged-off-at-six/              # V0.3 实测演示配置 (A3 + S3 + N3，16:9 24fps)
│   ├── christmas-pixel-parcel/         # V0.4 实测演示配置 (A4 + S4 + N4，9:16 24fps)
│   ├── scrap-paper-tailor/             # V0.5 实测演示配置 (A5 + S5 + N5，16:9 24fps 纯无声)
│   └── vermilion-seal/                 # V0.6 实测演示配置 (A6 + S6 + N3，16:9 24fps 水墨悬疑)
├── tests/test_pipeline.py              # 12 项端到端自动化集成测试 (unittest)
├── projects/<项目名>/                  # 本地生成工作区 (已入 .gitignore，不进 Git)
└── skills/directing-cat-stories/       # 核心开源 Skill 目录
    ├── SKILL.md                        # 核心导演调度入口
    ├── references/                     # 10 份按需加载制作手册
    ├── styles/                         # 视觉风格库 (A1 · A2 · A3 · A4 · A5 · A6)
    ├── stories/                        # 故事类型库 (S1 · S2 · S3 · S4 · S5 · S6)
    ├── narratives/                     # 叙事方式库 (N1 · N2 · N3 · N4 · N5)
    ├── templates/                      # 项目/角色/分镜/字幕样式/视频提示词模板
    ├── assets/                         # 共享资产合规说明
    └── scripts/                        # 12 个零第三方依赖 Python + FFmpeg 自动化脚本
```

扩展新模块的完整指南请参阅 [docs/architecture.md](docs/architecture.md)，全仓库及单个项目目录的**逐文件详细职责说明**请参阅 [docs/file-guide.md](docs/file-guide.md)。

---

## 环境依赖

- **Google Antigravity**（自带内置生图能力）
- **Python >= 3.10**（仅使用标准库，**无需 `pip install`**）
- **FFmpeg & FFprobe** 已加入系统 `PATH`（需包含 `libass` / `libx264` / `aac`）
  - Windows：`winget install Gyan.FFmpeg`
  - macOS：`brew install ffmpeg`
  - Linux：`sudo apt install ffmpeg`
- 拥有访问权限的 **Google Flow** 账号（`https://flow.google.com/`，使用你账户现有的模型额度，默认流程不要求额外配置 API Key）

---

## 完整出片流程 & 命令行参考

1. **自然语言立项**：走完 3 道交互式导演确认关卡，自动初始化项目并生成 `storyboard.html`；
2. **角色与分镜生图**：调用内置 Nano Banana 先生成角色定妆参考图，再复用参考图生成对应比例的分镜起始帧；
3. **Google Flow 出原生音视频（+ 可选全片 BGM）**：
   - 打开 `projects/<项目名>/storyboard.html`，点击 **Copy Video Prompt** 粘贴到 [Google Flow](https://flow.google.com/)（选 `视频` · `帧` · `Veo 3.1 - Lite`），下载存入 `clips/<shot_id>.mp4`；
   - *(可选)* 在工作台顶部 **配乐 BGM** 卡片一键复制纯器乐 Prompt，用 Gemini（制作音乐 · 纯音乐）/ Flow Music / Suno 生成并保存至 `audio/bgm.mp3`；
   - *(可选 · `N2`/`N3`/`N4` 自由接入外部配音 · `N5` 无声 Foley 台)* 打开工作台顶部的 **旁白配音（`N2`）**、**多角色对白配音（`N3`）**、**混合配音（`N4`）** 或 **无声 Foley（`N5`，自动导出 `prompts/foley_cuesheet.txt`）** 卡片（或读取标准化清单 `prompts/*_manifest.json`），接入自定义配音轨（`audio/narration.mp3` 或逐镜 `audio/vo_shot_01.wav`–`vo_shot_XX.wav`）放入 `audio/`，执行 `export_project.py` 自动完成三轨混音与 `-1.0 dB` 广播级限幅；若要覆盖 Flow 已有声音，加 `--mute-clip-audio` 即可。
4. **一键合成与验收**：

```bash
# 完整导出（剪辑 + 响度统一 + 可选 BGM/配音三轨混音 + 字幕烧录 + 封面 + 验收）
python skills/directing-cat-stories/scripts/export_project.py projects/<项目名>

# 接入外部自定义配音轨替换原有旁白/对白（0 Flow 点数）
python skills/directing-cat-stories/scripts/export_project.py projects/<项目名> --narration audio/narration.mp3 --mute-clip-audio

# 仅修改字幕文案/字号/暖金样式，基于 final_clean.mp4 秒级重烧（0 Flow 点数）
python skills/directing-cat-stories/scripts/export_project.py projects/<项目名> --only-subtitles

# 运行 12 项全链路自动化集成测试
python -m unittest discover -s tests -v
```

---

## 常见问题（FAQ）

- **为什么默认推荐使用 Google Flow Manual Mode？**
  实测中，`flow.google.com` 受限于浏览器文件上传安全保护与网页反自动化风控。配合本地 `storyboard.html` 工作台的一键复制与明确命名规范，既 100% 稳定合规，又能随时挑选最满意的一条镜头；如需浏览器辅助，可先由用户批量上传一次分镜图到 Flow 素材库，再每批 ≤ 2 镜温和生成。
- **修改字幕文案、字号或样式需要重新生成视频或消耗点数吗？**
  完全不需要。修改 `storyboard.json` 或 `project.json` 后运行 `export_project.py projects/<项目名> --only-subtitles`，会直接基于 `output/final_clean.mp4` 秒级重烧。
- **Windows 下烧录中文字幕会不会乱码或路径报错？**
  `generate_subtitles.py` 自动检测系统可用中文字体（Windows 默认 `Microsoft YaHei`，macOS 默认 `PingFang SC`，Linux 检测 `Noto Sans CJK SC`），`burn_subtitles.py` 通过在字幕目录内执行 FFmpeg 规避 Windows 盘符冒号转义问题。

---

## 开源许可

本项目采用 [MIT License](LICENSE) 开源。
