# AgentPDF

一个基于 Python 和大语言模型的 AI 论文助手。

## 已实现功能

- PDF 文本提取
- 论文文本保存为 txt
- 调用 NewAPI 兼容接口生成论文总结
- 将总结保存为 Markdown 文件

## 运行方式

1. 设置环境变量

```powershell
$env:NEWAPI_API_KEY="你的API密钥"
$env:NEWAPI_BASE_URL="你的NewAPI地址/v1"

2. 运行项目

python main.py
