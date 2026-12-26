# 看图拆招 · 这画面，提示词怎么写？

[![打包检查](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/release.yml/badge.svg?branch=main)](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/release.yml) [![线上版本核对](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/amethyst-cosmos/kantu-chaizhao/actions/workflows/verify.yml) [![问题](https://img.shields.io/github/issues/amethyst-cosmos/kantu-chaizhao?label=Issues)](https://github.com/amethyst-cosmos/kantu-chaizhao/issues)

[在 SkillHub 安装](https://skillhub.cn/skills/user_6ca367ee/kantu-chaizhao) · [查看技能](skills/kantu-chaizhao/SKILL.md) · [GitHub 历史版本](https://github.com/amethyst-cosmos/kantu-chaizhao/releases) · [反馈问题](https://github.com/amethyst-cosmos/kantu-chaizhao/issues/new/choose)

**猫没动，怎么就怼到脸上了？**

回放三遍，猫还趴在窗台上。再看一眼，前面的绿叶往两边滑开，后面的窗框慢慢变大。哦，原来是摄影机凑过去了。

发来一张图或一段视频，告诉「看图拆招」你最想学哪一招。它会把构图、光线、动作和运镜写成能直接复制的中文提示词。想学整条片子，也可以一镜一镜拆。

## 拆视频，连中间那一下也别漏

> 只拆橘猫睁眼这四秒。我要镜头往前走，猫可别跟着走。

你会拿到一段这样的提示词。

> 午后侧光照上木窗台。橘猫趴着，前爪交叠，下巴枕在爪上。摄影机从两片绿叶之间缓缓推近，叶子从画面两侧滑出。快到近景时停住，焦点落在猫眼上。猫只掀起一只眼皮，瞥一眼镜头，又慢慢闭上。四秒，一镜到底。

只看开头和结尾，这只猫睡得可香了。**中间那一眼，才是这镜头的笑点。**

- **首帧**　隔着叶子看猫，记住机位和起始构图。
- **中间关键帧**　留住猫掀眼皮的瞬间，分清谁在动、谁没动。
- **尾帧**　猫又闭眼了，镜头停在近景。

3.0 会逐镜提取首尾帧，遇到转身、落地、换焦或遮挡，再挑必要的关键帧。每张都写明用途和两个时间。比如这一镜从原片第 12 秒开始，猫在第 14 秒睁眼，放进视频工具时就用本镜第 2 秒。

## 想拿走哪一份？

- **HTML**　边看边拆。跳到某一镜回放，放大参考图，复制提示词，还能写备注。
- **Markdown 图文包**　把每镜的提示词、参考图和时间点一起带走。
- **纯文字**　说一句「只给我提示词」，就能直接复制去试。

抽帧、回放和文件导出取决于宿主工具。能读片但不能抽帧时，会给出可核实的选帧位置和用法。拆解不会自动生成视频，所用应用可能另计积分。

## 只发一张图，也能接着改

> 光线和衣服我都喜欢，就想换个人。还有，别把我的月亮改没了。

可以只改人物、背景或道具。手里有一张「差点意思」的生成图？把它和原图一起发来，圈出喜欢的地方，保留这些变化，再改偏了的部分。

参考图来自 [@sandmrk](https://x.com/sandmrk/status/2109872509839659216)。

> 把女乐师换成一位清俊沉静的青年男乐师。重新设计发式和衣领，保留银蓝薄纱、细密刺绣和弹琵琶的手势。

**图一 · 直接描述画面后生成**

![月下弹琵琶的男乐师，远处有灯火和廊桥](assets/musician-direct.png)

**图二 · 用看图拆招改写提示词后生成（早期示例）**

![身穿银鹤绣袍的男乐师，右上方是月亮，前景有白莲](assets/musician-rewritten.png)

两张图都只用文字生成。第二张保留了右上方的月亮和前景白莲，衣袖上的银鹤也很清楚，但人物向后仰了。想保留原图的半身构图，可以补上人物的姿势和画面边界。

> 上身保持直立，闭眼微微仰头。琴头伸出画面上沿，薄纱横过前景，挡住腰际和琴腹下部。保留袖口的银鹤刺绣，给我改好的完整提示词。

## 还想动哪儿？

- **换背景**　把庭院换成晨雾里的江边竹筏。让晨光透过袖纱，人物的动作和取景不变。
- **换道具**　把团扇换成一盏没点亮的六角纱灯。手指自然勾住提环，另一只手仍靠在脸旁。
- **接着上一稿改**　保留刚才改好的孔雀青外袖，只把里面的长裙换成酒红色，金绣别动。
- **对照两张图改词**　第一张是参考图，第二张是生成结果。我喜欢新衣服，帮我找出姿势和构图的差异，保留衣服再改一稿。

改稿时会回看原图，保留你已经确认的变化。换道具时会一起调整握法和遮挡，换背景时会考虑光影和倒影。看不清的衣纹可以顺着周围的花纹与褶皱补齐。

想自己改字，可以说「按人物、动作、服装、环境和镜头分段，再附一段合并稿」。只想拿到文字，可以说「只给完整提示词，先不画图」。

纯文字重画可能改变细节。需要尽量保留原图时，可以要求一份配合参考图使用的局部编辑指令。技能免费，读图和生图可能消耗所用应用的积分。

## 使用与署名

> 本次拆解使用了「看图拆招 3.0」，由紫宝星球提供。

每份拆解附一次声明，公开或交付时保留。可放在报告末尾、作品简介、片尾或随附说明中。

**可以署名接单、做广告和销售成品。转售技能、换名上架、付费集成或免署名须事先取得书面授权。**

- [3.0 使用许可](LICENSE) 覆盖本次新增的原创技能指令、示例及说明。许可全文随技能分发。
- [v1.4.1](https://github.com/amethyst-cosmos/kantu-chaizhao/tree/v1.4.1) 及此前已按 MIT 授权的内容保留 [MIT 许可](LICENSES/MIT.txt)，维护脚本、测试和自动化配置也按 MIT 提供。
- 素材、作品和第三方服务另有权利边界。请确认输入素材的使用依据。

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

## 素材来源

两张男乐师配图由生图工具根据两份中文提示词分别生成。

收音机[原图](https://commons.wikimedia.org/wiki/File%3AVintage_General_Electric_5-Transistor_Radio%2C_Model_677_%28Red%29%2C_GE%27s_First_Commerically_Produced_Transistor_Radio%2C_Made_in_the_USA%2C_Circa_1955_%288970945701%29.jpg)由 Joe Haupt 拍摄，使用 [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) 授权。对照图放大展示缩略图，生成图保留原有水印。
