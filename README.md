# KnowledgeFlow Chat Skill

让 Agent 在日常对话中默认用**知识树结构**回答，而不是只在整理资料时才画树。它约束回复如何组织，不生成文件，也不会把代码、命令或表格拆成树枝。

> 技能名是 `knowledgeflow-chat`。在日常对话中直接发送名字 `knowledgeflow-chat` 即可启用；Codex 的技能不使用 `/` 斜杠命令。

[![License: MIT](https://img.shields.io/badge/license-MIT-2f855a.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent-Skill-4c6ef5.svg)](SKILL.md)

![KnowledgeFlow Chat 在 Codex 中的知识树回复实测](docs/preview.png)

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
| `knowledgeflow-chat` | 在日常对话中组织回复结构 | 直接在聊天中以知识树格式回复 |

当用户明确要求导出或保存知识树时，交给 `knowledgeflow`；普通对话继续遵守 `knowledgeflow-chat` 的回复格式。

## 安装

### Codex

```bash
git clone https://github.com/Claire-in/knowledgeflow-chat-skill.git ~/.codex/skills/knowledgeflow-chat
```

也可以下载 Release 中的 `knowledgeflow-chat-skill.zip`，解压到 `~/.codex/skills/`，确保最终存在 `~/.codex/skills/knowledgeflow-chat/SKILL.md`。

其他支持 `SKILL.md` 的 Agent Skills 运行时，可将本仓库复制到对应的 skills 目录。

## 使用

直接发送技能名即可开启，也可以在同一句后面直接写问题：

```text
knowledgeflow-chat
```

```text
knowledgeflow-chat 为什么缓存会穿透？
```

Codex 的技能不是自定义 `/` 斜杠命令。支持 `$` 引用的界面也可以输入 `$knowledgeflow-chat`。

也可以直接说：

```text
开启知识树模式。
```

退出：

```text
恢复正常回复。
```

## 实测对比

顶部截图是启用 `knowledgeflow-chat` 后，Codex 对微服务治理问题的知识树回复。下图是同一问题保持普通分段回复时的实测效果：

![未启用知识树时的普通回复实测](docs/codex-terminal.png)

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
knowledgeflow-chat/
|-- SKILL.md
|-- agents/openai.yaml
|-- docs/
|   |-- codex-terminal.png
|   `-- preview.png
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
