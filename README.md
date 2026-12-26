<h1 align="center"><img src="assets/readme/icon.webp" width="40" height="40" align="absmiddle" alt=""> 看图拆招 3.0</h1>

<p align="center">
  <strong>这画面，提示词怎么写？</strong><br>
  从图片里拆出构图和光线，从视频里拆出动作和运镜，写成能直接用的中文提示词。
</p>

<p align="center">
  <a href="https://skillhub.cn/skills/user_6ca367ee/kantu-chaizhao"><strong>在 SkillHub 安装</strong></a>　·　
  <a href="https://github.com/amethyst-cosmos/kantu-chaizhao/releases/download/v3.0.0/kantu-chaizhao-3.0.0.zip">下载 3.0 技能包</a>　·　
  <a href="skills/kantu-chaizhao/SKILL.md">查看技能原文</a>
</p>

![橘猫趴在窗台上，镜头从绿叶间推近。中间它睁开一只眼，最后又闭上。](assets/readme/cat-sequence.webp)

<p align="center"><sub>AI 分镜示意　·　首帧，睡着了　／　关键帧，偷瞄一眼　／　尾帧，接着睡</sub></p>

## 拆视频 · 猫睡了整整四秒？

只看首尾两帧，差点就信了。**中间那一眼，才是这个镜头的笑点。**

安装后，附上视频，直接问它。

> 用看图拆招分析第 12 到 16 秒。猫动了，还是镜头动了？把偷瞄那一帧也挑出来，再给我一段能直接用的提示词。

**这四秒可以这样写**

```text
四秒，一镜到底。午后斜阳照上木窗台。
橘猫闭着眼，下巴枕在前爪上。
摄影机与猫眼齐平，从绿叶之间缓缓推近。
前景的叶子向画面两侧滑开。
第 2 秒，猫睁开一只眼，瞥向镜头。
头和前爪始终不动，镜头继续推近。
猫慢慢闭眼，镜头停在猫脸特写上。
```

3.0 会逐镜提取**首帧和尾帧**，再为转身、落地、换焦等容易漏掉的动作选**中间关键帧**。每张图都标明用途和时间。比如上面那一眼，回原片看要找 **00:14**，单独生成这一镜时用 **第 2 秒**。

## 拆图片 · 换个乐师，月亮可别搬家

> 把女乐师换成青年男乐师。保留弹琵琶的手势、银蓝薄纱和袖口刺绣。月亮留在右上角，白莲留在前景。

| 直接描述画面 | 用看图拆招改写提示词 |
| :---: | :---: |
| [![男乐师抱琵琶，满月在画面上方偏中，远处是灯火和廊桥](assets/readme/musician-direct.webp)](assets/musician-direct.png) | [![男乐师略向后仰，月亮在右上角，白莲在前景，衣袖有银鹤刺绣](assets/readme/musician-rewritten.webp)](assets/musician-rewritten.png) |

两张都是早期的文生图示例，点图可看大图。右图的月亮和白莲回到了想要的位置，乐师却向后仰了。把参考图和生成图一起发回去，就能**保留改对的地方，接着改姿势**。

> 保留右图的银鹤刺绣、月亮和白莲。让乐师上身坐直，头微仰。收紧到半身，琴头伸出画面上沿，给我改好的完整提示词。

<details>
<summary><strong>再试三种改法</strong>　换背景、换道具、借拍法</summary>

- **换背景**　把庭院换成晨雾里的江边竹筏。让晨光透过袖纱，弹琴的动作和取景不变。
- **换道具**　把团扇换成一盏没点亮的六角纱灯。手指自然勾住提环，另一只手仍靠在脸旁。
- **借拍法**　沿用橘猫那条片子的推镜。把主角换成窗台上的闹钟，第 2 秒闹铃响，钟身轻轻一颤。

</details>

## 想拿走哪一份？

| 你想做什么 | 发给看图拆招的话 |
| --- | --- |
| 复制提示词去试 | **“只给我中文提示词，每镜一段。”** |
| 边看边核对 | **“做成离线 HTML。”** 跳到指定镜头回放，放大参考帧，复制提示词，记下修改意见。 |
| 交给同事接着做 | **“给我 Markdown 图文包。”** 按镜号整理提示词、选帧用途、时间点和配图。 |

完整拆片默认提供 HTML 和 Markdown。技能包只含一个 `SKILL.md`，无需自建后台。

抽帧、回放和导出取决于你使用的应用。能读片但不能抽帧时，会列出选帧位置和用途。拆解不会自动生成视频，所用应用可能另计积分。

## 使用与署名

可以署名接单、做广告和销售成品。每份拆解附一次声明，公开或交付时保留，放在报告末尾、作品简介、片尾或随附说明中即可。

> 本次拆解使用了「看图拆招 3.0」，由紫宝星球提供。

**转售技能、换名上架、对外付费集成或免署名须事先取得书面授权。** 详见 [3.0 使用许可](LICENSE)。旧版已按 MIT 授权的内容、维护脚本、测试及自动化配置保留 [MIT 许可](LICENSES/MIT.txt)。

[反馈问题](https://github.com/amethyst-cosmos/kantu-chaizhao/issues/new?template=report.yml) · [版本记录](CHANGELOG.md) · [历史下载](https://github.com/amethyst-cosmos/kantu-chaizhao/releases) · [紫宝星球](https://github.com/amethyst-cosmos)

<details>
<summary>素材来源与维护记录</summary>

- 橘猫三联图由 AI 生成，用来示意同一镜头里的三个时刻。图中的动作和文中的时间点均为教学示例。
- 乐师案例的构图参考来自 [@sandmrk](https://x.com/sandmrk/status/2109872509839659216)。上方两张图由生图工具根据两份中文提示词分别生成。请确认你有权使用自己的参考素材。
- [收音机对照图](assets/comparison.png)和[对应提示词](assets/radio-prompt.txt)展示低清输入下的材质、旋钮大小和画幅偏差。[原图](https://commons.wikimedia.org/wiki/File%3AVintage_General_Electric_5-Transistor_Radio%2C_Model_677_%28Red%29%2C_GE%27s_First_Commerically_Produced_Transistor_Radio%2C_Made_in_the_USA%2C_Circa_1955_%288970945701%29.jpg)由 Joe Haupt 拍摄，采用 [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) 授权。对照图放大了缩略图，生成图保留原有水印。
- [发布步骤](RELEASING.md) · [打包检查](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/release.yml) · [核对 SkillHub 线上版](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/verify.yml) · [问题列表](https://github.com/amethyst-cosmos/kantu-chaizhao/issues)
- 提交问题时请说明版本、应用和模型。公开反馈前请移除个人信息和私密素材。

</details>
