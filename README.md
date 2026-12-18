# MedFlow · 医疗科研文献研究工作流

受 [DeerFlow](https://github.com/bytedance/deer-flow) 的深度研究思想启发，独立实现的教学原型，并非 DeerFlow fork，也不代表字节项目贡献。

## 快速开始

需要 Python 3.10+，无需 pip 安装。解压后在终端进入 MedFlow 文件夹：

```bash
python medflow.py
```

Windows 如无 python 命令可试 `py medflow.py`；macOS 可用 `python3 medflow.py`。打开浏览器访问 http://127.0.0.1:8765 。先点“离线演示”，再尝试真实检索（建议英文关键词）。停止服务：Ctrl+C。

## 可选：连接大模型

不配置密钥也可检索 PubMed 并导出证据清单。接入支持 OpenAI Chat Completions 格式的服务时，配置环境变量 `LLM_BASE_URL`（含服务要求的版本路径）、`LLM_API_KEY`、`LLM_MODEL`。例如 macOS/Linux：

```bash
export LLM_BASE_URL='你的服务 API 基础地址'
export LLM_API_KEY='你的密钥'
export LLM_MODEL='服务商提供的模型 ID'
python3 medflow.py
```

Windows PowerShell 使用 `$env:LLM_BASE_URL='...'` 等同名环境变量。密钥只留在本机，不上传 GitHub。配置后真实检索模式会将问题和摘要发送给模型服务商，可能产生费用，不得输入患者隐私。离线演示不会调用模型或网络。

## 架构

Planner（规则式查询扩展） → Researchers（两个并行 PubMed 检索任务，合并获取摘要） → Reviewer（PMID 去重、引用编号） → Writer（默认原文证据清单，可选 LLM 综合，检查引用编号）。

- `medflow.py`：HTTP 服务、工作流和 PubMed 接口；仅监听本地地址。
- `index.html`：单页交互界面、来源链接和 Markdown 导出。
- `demo.json`：虚构测试数据，不是真实文献。
- `test_medflow.py`：单元测试，运行 `python -m unittest -v`。

## 当前限制

这是固定工作流而非自治多智能体框架；未使用 LangGraph、RAG、长期记忆或沙箱。PubMed 每个任务最多取 5 条，不是系统综述。引用检查只确认编号存在，不保证结论正确；真实检索依赖网络，模型调用需自行配置。不可用于诊疗。后续可实现任务状态图、人工审核、文献质量评估、检索召回评测与真实用户测试。

建议学习者逐步重写模块、提交真实 Git 记录、记录测试结果，不把 AI 生成的原型冒充独立开发经验。
