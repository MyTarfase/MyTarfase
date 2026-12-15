# 同一个 TOML 字段，换个写法就读不到了？

[其他语言与练习](field-notes.md) · Tarfase 技术笔记 · 2026 年 12 月 15 日

下面是两个**独立的文件**。猜一猜，哪一个能让程序读到团队代号 `blue`？不用安装任何软件。

**甲 · 内联表**

```toml
[mcp_servers.demo]
http_headers = { X-Demo-Team = "blue" }
```

**乙 · 嵌套表**

```toml
[mcp_servers.demo]
[mcp_servers.demo.http_headers]
X-Demo-Team = "blue"
```

**两个都能。** TOML 解析器会把它们读成相同的结构。找到 `mcp_servers` 下的 `demo`，进入 `http_headers`，再取出 `X-Demo-Team` 即可。

如果程序只在第一行表头之后搜索，遇到下一行表头就停止，乙就会漏读。再做一次反向测试。把甲的第二行改成下面这行，逐行搜索可能仍然声称找到了 `blue`。

```toml
# http_headers = { X-Demo-Team = "blue" }
```

这一行是注释。现在配置中没有该字段。写回归测试时，至少要检查两种写法都能读到，而且注释不会被误读。

## 这个例子从哪里来？

在一次内部离线测试中，[Tarfase Switch](https://github.com/qbicorn/tarfase-switch) 的写入逻辑把 Codex 的请求头放进嵌套表，[Skydiver](https://github.com/qbicorn/skydiver) 的旧读取逻辑漏掉了它。我们添加了两项回归测试。修改前两项都失败，应用源码补丁后，记忆模块的 12 项测试全部通过。[查看复现过程和补丁](Handoff-proof.md)。

上面的团队代号是虚构的。可选的[单文件练习](toml_handoff.py)用十组教学数据演示文本搜索和结构化解析的差异。它不读取你的配置，也不测试真实连接。

本文由 Tarfase 团队与 Codex 协作整理。两款应用的 macOS v1.0.0 下载包均未经 Apple 公证。修复尚未包含在这些下载包中。

[了解 Tarfase 如何为编程助手提供团队决策](https://tarfase.com/coding-agent?utm_source=github&utm_medium=referral&utm_campaign=tarfase_field10&utm_content=notes_zh)
