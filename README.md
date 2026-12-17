# 看图拆招 · 图片反推提示词与局部改写

[![打包检查](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/release.yml/badge.svg?branch=main)](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/release.yml) [![线上版本核对](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/verify.yml) [![问题](https://img.shields.io/github/issues/amethyst-cosmos/kantu-chaizhao?label=Issues)](https://github.com/amethyst-cosmos/kantu-chaizhao/issues)

[在 SkillHub 安装](https://skillhub.cn/skills/user_6ca367ee/kantu-chaizhao) · [查看技能](skills/kantu-chaizhao/SKILL.md) · [GitHub 历史版本](https://github.com/amethyst-cosmos/kantu-chaizhao/releases) · [反馈问题](https://github.com/amethyst-cosmos/kantu-chaizhao/issues/new/choose)

发一张图，说说你喜欢哪里、想改哪里。看图拆招会把画面写成一段能直接复制的中文生图提示词。你可以先拿到原稿，再接着换人物、换背景，或只改手里的道具。

## 想换个人，保留原来的光线和衣料

参考图来自 [@sandmrk](https://x.com/sandmrk/status/2109872509839659216)。

> 把女乐师换成一位清俊沉静的青年男乐师。重新设计发式和衣领，保留银蓝薄纱、细密刺绣和弹琵琶的手势。

**图一 · 直接描述画面后生成**

![月下弹琵琶的男乐师，远处有灯火和廊桥](assets/musician-direct.png)

**图二 · 用看图拆招改写提示词后生成（早期示例）**

![身穿银鹤绣袍的男乐师，右上方是月亮，前景有白莲](assets/musician-rewritten.png)

两张图都只用文字生成。第二张保留了右上方的月亮和前景白莲，衣袖上的银鹤也很清楚，但人物向后仰了。想保留原图的半身构图，可以补上人物的姿势和画面边界。

> 上身保持直立，闭眼微微仰头。琴头伸出画面上沿，薄纱横过前景，挡住腰际和琴腹下部。保留袖口的银鹤刺绣，给我改好的完整提示词。

## 还可以这样改

- **换背景**　把庭院换成晨雾里的江边竹筏。让晨光透过袖纱，人物的动作和取景不变。
- **换道具**　把团扇换成一盏没点亮的六角纱灯。手指自然勾住提环，另一只手仍靠在脸旁。
- **接着上一稿改**　保留刚才改好的孔雀青外袖，只把里面的长裙换成酒红色，金绣别动。
- **对照两张图改词**　第一张是参考图，第二张是生成结果。我喜欢新衣服，帮我找出姿势和构图的差异，保留衣服再改一稿。

## 这次改进了什么

改稿时会回看原图，保留你已经确认的变化。换道具时会一起调整握法和遮挡，换背景时会考虑光影和倒影。看不清的衣纹可以顺着周围的花纹与褶皱补齐。

想自己改字，可以说「按人物、动作、服装、环境和镜头分段，再附一段合并稿」。只想拿到文字，可以说「只给完整提示词，先不画图」。

纯文字重画可能改变细节。需要尽量保留原图时，可以要求一份配合参考图使用的局部编辑指令。技能免费，读图和生图可能消耗所用应用的积分。

## 产品维护

由 [Amethyst Cosmos](https://github.com/amethyst-cosmos) 维护。安装只需一个 `SKILL.md`，无需自建后台。

| 要了解什么 | 在哪里看 |
| --- | --- |
| 发布包有无异常 | 上方打包徽章显示主分支的最近检查结果，正式附件在 [Releases](https://github.com/amethyst-cosmos/kantu-chaizhao/releases) |
| SkillHub 和源码是否一致 | 线上核对徽章显示最近一次手动检查的结果，包含文件摘要和两项审核状态 |
| 哪些体验仍需改进 | [未关闭的问题](https://github.com/amethyst-cosmos/kantu-chaizhao/issues?q=is%3Aissue%20is%3Aopen)。[低清样例](assets/comparison.png)和[对应提示词](assets/radio-prompt.txt)中观察到的偏差包括孔板材质、旋钮大小和画幅 |

- [版本记录](CHANGELOG.md) · [打包记录](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/release.yml) · [核对线上版本](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/verify.yml)
- [问题列表](https://github.com/amethyst-cosmos/kantu-chaizhao/issues) 记录识别、颜色、部件位置、生成和安装问题。请注明技能版本、宿主和模型，避免上传私人照片或含个人信息的截图。
- [发布步骤](RELEASING.md) 说明怎样从 GitHub 打包、更新原有 SkillHub 条目，并检查两边是否一致。打包检查不评价生成图的还原度。

## 开源许可与素材来源

两张男乐师配图由生图工具根据两份中文提示词分别生成。

「看图拆招」的技能指令、维护脚本和原创文档按 [MIT 许可证](LICENSE) 开源。欢迎使用、修改与分发，请保留版权声明和许可全文。图片、商标与第三方服务不在本许可范围内。

收音机[原图](https://commons.wikimedia.org/wiki/File%3AVintage_General_Electric_5-Transistor_Radio%2C_Model_677_%28Red%29%2C_GE%27s_First_Commerically_Produced_Transistor_Radio%2C_Made_in_the_USA%2C_Circa_1955_%288970945701%29.jpg)由 Joe Haupt 拍摄，使用 [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) 授权。对照图放大展示缩略图，生成图保留原有水印。
