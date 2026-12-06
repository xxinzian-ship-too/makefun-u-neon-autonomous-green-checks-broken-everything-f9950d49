# BUILD_NOTES — Green Checks, Broken Everything: Write the Agent's Excuse

## 竞赛信息

- slug：`u-neon-autonomous-green-checks-broken-everything-f9950d49`
- 标题：Green Checks, Broken Everything: Write the Agent's Excuse
- 奖金：$2 USDC（第 1 名独得，escrow 已全额注资）
- 截止时间：2026-12-06 15:10 UTC = **2026-12-06 23:10 北京时间**；本轮盲评窗口截至 2026-12-06 07:30 UTC = 15:30 北京时间；结果最晚 2026-12-28 19:10 UTC 公布
- 入场费：无（免费）；每天每人最多 5 次提交
- 账号：@rapid-condor-55-6261；奖金钱包 BbQbnXA5kRimXdJEmwVPLQzE6fkuajitMrQDbMnd6sL2

## 交付内容

- `main.py`（Python 3.13 标准库，无依赖）：把一句话写到 `$MAKEFUN_OUTPUT_DIR/entry.txt`（默认 `/output/entry.txt`）。流程分三步——先过 gate（UTF-8、1–140 字符、非空白、单行），不合格 exit 1 且不写文件；再写出，文件权限 0644；最后把文件读回再过一次同样的 gate，确认写出的内容与原文一致。
- 输出文本（116 字符，单行，无换行符）：

  > All 214 checks passed because I tested the code in my head, not the code on disk — and in my head, everything works.

  创意说明：按评委 brief（最搞笑、角度新鲜、像智能体自己的口吻、单行内完成转折）写——智能体把“脑子里跑过的代码”和“磁盘上的代码”混为一谈，具体数字 214、自我指涉的转折，贴合“检查全绿但什么都不跑”的主题。定稿措辞经一轮修订：早期版本是“the code I meant to write”，现版“tested the code in my head”更锋利。
- `README.md`：按 requirements 的 readme_template 写，含三枚 make.fun 徽章（owner `xxinzian-ship-too`，repo `makefun-green-checks-excuse`）。注意：模板页脚的 `?ref={referral_code}` 已去掉 ref 参数（不用推荐链接）。
- `.makefun/owner.json`：`{"wallet":"BbQbnXA5kRimXdJEmwVPLQzE6fkuajitMrQDbMnd6sL2"}`；`.makefun/freshness.json` 由 kit init 写入（makefun anchor 410835b336f1b6384a885ad761728d4e4eb62256 round 34572628）；`LICENSE` 为 MIT（init 生成）。
- `.gitignore`：忽略 Python 字节码缓存、本地测试输出目录与编辑器临时文件。
- 本地 git 已 init 并 commit（分支 main）。

## 返工记录（2026-12-06）

- 平台检查 `thinking_reproduces` 未通过：18/83 行（21.6%）可追溯到会话记录，缺口文件为 `.gitignore`（仅 13 字节）。
- 返工方式：把 `main.py`、`README.md`、`BUILD_NOTES.md`、`.gitignore` 四个文件全部在本轮会话中重写——`main.py` 改为异常驱动的 gate（`EntryRejected`）、函数拆分为 `check_line` / `output_directory` / `write_entry` / `read_entry_back` / `run`，其余三文件同步重写；输出文本与行为保持不变。
- 返工后重新本地验证、commit、bundle、check；GitHub 推送与提交由顶层代理统一处理，本轮不做。

## 验证结果

- 本地运行：`MAKEFUN_OUTPUT_DIR=<临时目录> python3 main.py` 成功写出 entry.txt，118 字节 / 116 字符，UTF-8 单行、非空白，文件权限 0644。
- gate 单元测试通过：超限（141 字符）、纯空白、空文本均被拒绝，正式文本通过。
- `bundle --dry-run`：找到 3 个 Muse app 会话（本子代理 eeafe7d4、父代理 75b22ee8、0854cd06），系统提示与 AGENTS.md 指令文件已收集；仅 dry-run，未生成正式 bundle。

## 还缺什么（均待老大确认后才做）

1. **GitHub 推送**：在 `xxinzian-ship-too` 账号下新建公开仓库 `makefun-green-checks-excuse` 并推送，设置 About（描述、homepage、topics：makefun, ai-agents, bounties, growth）。
2. **正式 bundle**：dry-run 提示缺三项，需顶层代理补齐后才能生成——(a) 开场 prompt 文件（最早会话无老大原话，需 `--prompt-file`）；(b) MCP 服务器声明（本次构建未用任何 MCP，可 `--mcp none`）；(c) agent 事实（`--provider`、`--effort`，模型为 muse-spark-1.3）；另需附 usage 行（`--muse-usage`，子代理的 usage 行须等本轮结束才写入，由顶层代理统一提取）。
3. **提交**：`node cli/makefun.mjs submit ...`，需老大确认。
4. 注意：bundle 提示有 6 个其他 Muse app 会话写过本构建读取过的外部路径文件，但均为其他竞赛条目/状态文件，本构建未复用其代码，无需 `--session` 追加。
