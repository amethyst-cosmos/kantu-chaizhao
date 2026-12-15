## 只给一张模糊小图，能画出什么？

把图发给「看图拆招」，先拿到一段能改的提示词。你可以直接用它画一张，也可以先换颜色、换场景，再看看哪一版更像你心里的画面。

![左边是放大的低清原图，中间是混元 4 反推的提示词要点，右边是 WorkBuddy 只用文字生成的新图](https://skillhub-1388575217.cos.accelerate.myqcloud.com/skill-overview-images/uploads/867519/cfb9e6f9c34c48779eaa2e6fd5049af0.png)

这次只给了 WorkBuddy 一张 **120 × 80 像素**的小图，没告诉它物品名称。混元 4 看图写词，内置 ImageGen 按完整提示词画了一次。下面把同一任务里的过程拆开，方便你跟着试。

## 1　原图放在哪里？

安装技能后，在 WorkBuddy 点 **新建任务**，选择能看图的模型。把自己的照片拖进底部输入框，看到缩略图后，连同下面这句话一起发送。

> 用看图拆招，先判断图里是什么，说说你从哪里看出来的。再给我一段可以直接拿去生图的提示词。看不清的地方别猜，先不画图。

想试同一个例子，可以保存下面这张[原始小图](https://skillhub-1388575217.cos.accelerate.myqcloud.com/skill-overview-images/uploads/867519/28667cf9ea2c4da5a764422c4c749cb0.jpg)。这就是混元 4 拿到的全部画面。

![实际输入的原始缩略图，120 × 80 像素](https://skillhub-1388575217.cos.accelerate.myqcloud.com/skill-overview-images/uploads/867519/28667cf9ea2c4da5a764422c4c749cb0.jpg)

## 2　第一步会得到什么？

**一个判断，加一段可编辑的文字。** 混元 4 看到了正面左边的密集小孔、右边的金色旋钮和顶部的细槽，判断它最像一台复古便携式收音机。品牌和型号看不清，就留空。

**反推提示词（精简版）**

> 一台复古便携式收音机，酒红色亮面圆角机身。正面左边六成布满斜向排列的小孔，右边是一枚带宽金环的红色旋钮。顶部靠右有一道细槽。从左前方稍稍俯拍，露出顶面和较暗的左侧面。浅灰白背景，柔和顶光，产品居中，3:2 横向棚拍。

只想要提示词，到这里就可以把这段话复制走。比如你喜欢金色旋钮，却想要一台奶白色的收音机，只要把「酒红色」改成「奶白色」就能试。

## 3　把文字交给生图工具，会得到什么？

在同一个对话里继续说，不用再上传图片。

> 只用刚才那段提示词生成一张 1K 图片。生图时不附原图或参考图。把新图和原图对照，告诉我哪里画对了，哪里变了。

![WorkBuddy 内置 ImageGen 实际生成的 1024 × 1024 收音机，保留右下角生成标记](https://skillhub-1388575217.cos.accelerate.myqcloud.com/skill-overview-images/uploads/867519/17d4dedf4dc1424ba6365ed8f00f3f0e.png)

**这就是那次生成的[完整图片](https://skillhub-1388575217.cos.accelerate.myqcloud.com/skill-overview-images/uploads/867519/17d4dedf4dc1424ba6365ed8f00f3f0e.png)。** 红色机身、右侧金色旋钮和左前方视角都保留了。仔细看，红色面板上的小孔变成了一整片银色网罩，旋钮也变大了。提示词写了横幅，实际得到的是方图。新图更清楚，但细节是模型重新画的。

## 4　下一轮，改成你想要的样子

**想更接近原图**，先只改偏差最明显的一处。

> 把正面改成酒红色穿孔面板。小孔直接开在外壳上，孔与孔之间仍是红色，不要加银色金属网。保留旋钮和拍摄角度，先给我改好的提示词。

**想做自己的版本**，可以从刚生成的新图再拆一次。

> 用看图拆招反推刚才的新图。保留圆角和黄铜旋钮，把外壳换成奶白色，放到清晨有阳光的木质床头柜上。先给我新提示词，等我说画再生成。

每轮把喜欢的图和对应的提示词一起存下来。以后想让一组图拥有相同的光线、配色和质感，还可以让它把这些特征整理成一份七层风格 JSON，换个主角接着用。

---

由 [Amethyst Cosmos](https://github.com/amethyst-cosmos/kantu-chaizhao) 维护。可以在 GitHub [查看历史版本](https://github.com/amethyst-cosmos/kantu-chaizhao/releases)，也可以[反馈问题](https://github.com/amethyst-cosmos/kantu-chaizhao/issues/new/choose)。反馈时请注明技能版本、使用的模型和出现偏差的步骤，避免附上私人照片或账号信息。

技能免费，无需自建后台。读图和生图可能消耗 WorkBuddy 积分。只要提示词时可跳过生图。

原图由 Joe Haupt 拍摄，来自 [Wikimedia Commons](https://commons.wikimedia.org/wiki/File%3AVintage_General_Electric_5-Transistor_Radio%2C_Model_677_%28Red%29%2C_GE%27s_First_Commerically_Produced_Transistor_Radio%2C_Made_in_the_USA%2C_Circa_1955_%288970945701%29.jpg)，按 [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) 使用。对照图将网页缩略图放大排版。
