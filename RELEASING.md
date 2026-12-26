# 发布与核对

此仓库由 Amethyst Cosmos 维护。GitHub 记录源码、发布包和问题，SkillHub 继续使用 [原有条目](https://skillhub.cn/skills/user_6ca367ee/kantu-chaizhao)。

1. 修改 `skills/kantu-chaizhao/SKILL.md`，同步更新 `version`、`metadata.version` 和 `CHANGELOG.md` 的首个版本号。若更新说明图文，使用 [SkillHub.md](SkillHub.md) 和 [assets](assets/musician-rewritten.png) 保存公开资料。
2. 核对根目录 `LICENSE` 与技能内的 3.0 许可、`LICENSES/MIT.txt` 与技能内的旧版声明。更新时保留旧版授权边界。先运行 `python3 -m unittest discover -s tests`，再运行 `python3 scripts/package.py`，检查单文件安装包。在 GitHub 上查看「打包检查与发布」结果。需要实测时，使用 README 的人物改写示例核对姿态、构图和衣料，也可用[低清图样例](assets/comparison.png)核对品类、部件和配色。
3. 确定要发布后，给通过检查的提交打上对应版本标签并推送，例如 `v3.0.0`。GitHub Actions 会验证版本号，在 [Releases](https://github.com/amethyst-cosmos/kantu-chaizhao/releases) 生成仅含技能文件的 ZIP 和 SHA256SUMS。请使用发布附件，仓库源码包还包含示例、文档和维护脚本。
4. 在 SkillHub 的「我的 Skills」更新原条目。核对账号、原有标识、图标、自定义概述与许可范围，使用已校验的 Release 附件。在简介和概述中保留署名与商业限制。如平台强制整包使用冲突许可，暂停提交。新建条目会分散原有下载记录。GitHub 版本的发布与 SkillHub 提交审核是两个步骤。
5. SkillHub 审核通过后，在 Actions 中手动运行「核对 SkillHub 线上版本」，或在相同版本执行 `python3 scripts/package.py --verify`。公开接口将用于核对归属、版本、文件列表、SHA-256 和两项审核状态。若遇到网络故障，可先在本机复核。查看 [腾讯文件接口文档](https://github.com/Tencent/skillhub/blob/main/docs/api/files.md)。

无需把 SkillHub 密钥存入仓库。当前流程不会在普通提交或拉取请求中发布。
