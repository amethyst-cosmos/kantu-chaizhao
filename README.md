# 看图拆招 · 图片逆生成

[![打包检查](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/release.yml/badge.svg?branch=main)](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/release.yml) [![线上版本核对](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/verify.yml) [![问题](https://img.shields.io/github/issues/amethyst-cosmos/kantu-chaizhao?label=Issues)](https://github.com/amethyst-cosmos/kantu-chaizhao/issues)

把一张照片变成可以改写的提示词。留下喜欢的构图和光线，换个颜色或换个场景，再用文字画一张新的。

[在 SkillHub 安装](https://skillhub.cn/skills/user_6ca367ee/kantu-chaizhao) · [查看技能](skills/kantu-chaizhao/SKILL.md) · [下载发布包](https://github.com/amethyst-cosmos/kantu-chaizhao/releases) · [反馈问题](https://github.com/amethyst-cosmos/kantu-chaizhao/issues/new/choose)

![左侧是低清收音机照片，中间是反推要点，右侧是只用文字生成的新图](assets/comparison.png)

## 在 WorkBuddy 里试一次

**第一步，把图发给它。** 新建任务，选能读图的模型。把照片拖进底部输入框，连同下面这句话一起发。也可以保存[这张 120 × 80 的小图](assets/input.jpg)来试。

> 用看图拆招，判断图里的物品，告诉我识别依据，再给我一段能直接用于生图的提示词。看不清的地方别猜，先不画图。

**第二步，改你想改的词。** 实测时没有给出品名。混元 4 从左侧的孔阵、右侧的金色旋钮和顶部细槽判断它是复古便携式收音机。下面是精简后的提示词。

> 一台酒红色的复古便携式收音机，圆角亮面机身。正面左侧是排列紧密的小孔，右侧是带宽金环的红色旋钮。左前方微俯拍，背景为浅灰白色，柔和顶光，横向棚拍。

**第三步，让它用文字画一张。** 在同一个对话中继续发送。

> 只用刚才的提示词生成一张 1K 图片，生图时不附原图或参考图。比较新图与原图，指出最值得先改的细节。

[实际生成图](assets/output.png)保留了右侧旋钮和拍摄方向。红色孔板变成了银色网罩，横幅也变成了方图。下一轮可以要求“小孔直接开在酒红色外壳上，孔间仍是红色”，也可以保留黄铜旋钮，把机身换成奶白色。

本次实测在同一任务内完成。混元 4 看图写词，WorkBuddy 报告内置 ImageGen 仅收到完整提示词。成图细节由模型重绘。技能免费，宿主读图和生图可能消耗积分。

## 产品维护

由 [Amethyst Cosmos](https://github.com/amethyst-cosmos) 维护。安装只需一个 `SKILL.md`，无需自建后台。

| 要了解什么 | 在哪里看 |
| --- | --- |
| 发布包有无异常 | 上方打包徽章显示主分支的最近检查结果，正式附件在 [Releases](https://github.com/amethyst-cosmos/kantu-chaizhao/releases) |
| SkillHub 和源码是否一致 | 线上核对徽章显示最近一次手动检查的结果，包含文件摘要和两项审核状态 |
| 哪些体验仍需改进 | [未关闭的问题](https://github.com/amethyst-cosmos/kantu-chaizhao/issues?q=is%3Aissue%20is%3Aopen)。低清样例中观察到的偏差包括孔板材质、旋钮大小和画幅 |

- [版本记录](CHANGELOG.md) · [打包记录](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/release.yml) · [核对线上版本](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/verify.yml)
- [问题列表](https://github.com/amethyst-cosmos/kantu-chaizhao/issues) 记录识别、颜色、部件位置、生成和安装问题。请注明技能版本、宿主和模型，避免上传私人照片或含个人信息的截图。
- [发布步骤](RELEASING.md) 说明怎样从 GitHub 打包、更新原有 SkillHub 条目，并检查两边是否一致。打包检查不评价生成图的还原度。

## 开源许可与素材来源

「看图拆招」的技能指令（含已发布的 v1.3.2）、维护脚本和原创文档按 [MIT 许可证](LICENSE) 开源。欢迎使用、修改与分发，请保留版权声明和许可全文。图片、商标与第三方服务不在本许可范围内。

收音机[原图](https://commons.wikimedia.org/wiki/File%3AVintage_General_Electric_5-Transistor_Radio%2C_Model_677_%28Red%29%2C_GE%27s_First_Commerically_Produced_Transistor_Radio%2C_Made_in_the_USA%2C_Circa_1955_%288970945701%29.jpg)由 Joe Haupt 拍摄，使用 [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) 授权。对照图放大展示缩略图，生成图保留 WorkBuddy 水印。
