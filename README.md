# github-x-post

给 GitHub 仓库写 X（推特）推广文案的 Agent Skill：先核对仓库事实，再写一篇「卧槽！！」风格的长帖和一条 280 以内的短版，并自动检查字数。

## 安装

电脑上有 Node.js 时运行：

```bash
npx skills add https://github.com/xhy1040050653/github-x-post
```

会自动装到本机支持的工具（Claude Code、Codex、Cursor、OpenCode 等）。也可以把整个文件夹复制到对应工具的 skills 目录，例如 Claude Code 的 `~/.claude/skills/github-x-post/`。

## 用法

发一个仓库链接并说「写个文案」：

```text
https://github.com/owner/repo 给我文案
```

## 它会做什么

1. 拉仓库数据、读 README 和代码，整理事实清单和「不能写的话」
2. 写长帖：卧槽开头 → 以前 / 现在对比 → 1️⃣~5️⃣ 亮点 → 装法零门槛 → ⚠️ 提醒 → 链接
3. 写免会员能发的短版，附 2~3 个备选开头
4. 用 `scripts/x_len.py` 按 X 规则测字数
5. 提醒发法：正文不附图，让链接自动生成 GitHub 卡片

越狱、逆向接口、多账号、绕过风控、论文代写这类功能不会被推荐。

## 文件

- `SKILL.md`：流程、模板和规则
- `references/examples.md`：两篇范文
- `scripts/x_len.py`：X 字数检查（`python scripts/x_len.py posts.md`）
