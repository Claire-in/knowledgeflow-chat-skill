# KTree（KnowledgeFlow Chat）

让 Agent 在日常对话中默认用**知识树结构**回答，而不是只在整理资料时才画树。它约束回复如何组织，不生成文件，也不会把代码、命令或表格拆成树枝。

> v1.1.0 起技能名缩短为 `ktree`，调用方式是 `$ktree`。仓库名称保持不变，原有整理工具 `knowledgeflow` 不受影响。

[![License: MIT](https://img.shields.io/badge/license-MIT-2f855a.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill-4c6ef5.svg)](SKILL.md)

```text
分布式缓存上线方案
├─ 一致性
│  ├─ 订单状态：延迟双删，已确定
│  └─ 库存缓存：允许秒级短暂不一致，3 秒内收敛（待压测）
├─ 故障降级
│  ├─ Redis 不可用：订单读取直连数据库并限流
│  └─ 库存查询：返回最近一次快照，提示稍后重试
└─ 上线前
   ├─ 缓存击穿压测
   ├─ 主从切换演练
   └─ 降级开关回滚验证
```

## 行为

- 激活后，当前对话的后续实质回答持续使用知识树，不需要每轮重复提醒。
- 适用于解释、分析、对比、方案、排障、评审、教学和决策建议。
- 问候、简单确认和一句状态反馈保持自然；代码、命令、表格和成稿保持原格式。
- 说“恢复正常”“不用知识树”“普通回复”或“关闭知识树”后，切回普通格式。
- 再说“开启知识树”或“用知识树回复”即可恢复。
- 本技能不生成 JSON、HTML 或画布文件。

## 与整理工具的关系

两个技能可以同时安装，职责不同：

| 技能 | 用途 | 输出 |
| --- | --- | --- |
| [`knowledgeflow`](https://github.com/Claire-in/knowledgeflow-skill) | 把长对话或资料整理成知识树文件 | `knowledge-tree.json`、交互 HTML 画布 |
| `ktree` | 在日常对话中组织回复结构 | 直接在聊天中以知识树格式回复 |

当用户明确要求导出或保存知识树时，交给 `knowledgeflow`；普通对话继续遵守 `ktree` 的回复格式。

## 安装

### Codex

```bash
git clone https://github.com/Claire-in/knowledgeflow-chat-skill.git ~/.codex/skills/ktree
```

也可以下载 Release 中的 `ktree-skill.zip`，解压到 `~/.codex/skills/`，确保最终存在 `~/.codex/skills/ktree/SKILL.md`。

其他支持 `SKILL.md` 的 Agent Skills 运行时，可将本仓库复制到对应的 skills 目录。

## 使用

显式开启：

```text
$ktree 用知识树回复我接下来的问题。
```

Codex 的 Skill 用 `$` 调用，不走 `/` 斜杠命令。

也可以直接说：

```text
开启知识树模式。
```

退出：

```text
恢复正常回复。
```

隐式触发由宿主 Agent 根据技能描述和当前请求决定。若想尽量降低误触发，可在 `agents/openai.yaml` 添加：

```yaml
policy:
  allow_implicit_invocation: false
```

## 新对话默认开启

Skill 只规定被调用后的行为，不能单独保证每个新对话都自动加载。若希望所有新对话默认进入知识树模式，请在 Codex 的全局 `AGENTS.md` 或自定义指令中加入 [examples/AGENTS.md.snippet](examples/AGENTS.md.snippet) 的内容。

该全局规则只让实质回答默认使用知识树；用户在当前对话说“恢复正常”后，后续保持普通格式，直到再次开启。问候、确认和简单操作反馈不受影响。

## 示例

- [examples/replies.md](examples/replies.md)：解释、对比和模式切换的回复样例
- [examples/AGENTS.md.snippet](examples/AGENTS.md.snippet)：新对话默认开启的全局指令片段

## 目录

```text
ktree/
|-- SKILL.md
|-- agents/openai.yaml
|-- examples/
|   |-- AGENTS.md.snippet
|   `-- replies.md
|-- scripts/check_repo.py
`-- .github/workflows/ci.yml
```

## 检查

```bash
python scripts/check_repo.py
```

## 许可

[MIT License](LICENSE)
