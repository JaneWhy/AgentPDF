# AgentPDF

AgentPDF 是一个基于 Python、Streamlit 和大语言模型 API 的 AI 论文助手，支持上传 PDF 论文，自动解析论文内容，并生成结构化中文论文总结。


## 当前功能

- 支持上传 PDF
- 支持 PDF 文本提取
- 支持大模型生成论文总结
- 支持网页展示总结
- 支持下载 Markdown
- 支持查看提取文本预览
- 支持无法解析 PDF 时给出提示

## 运行方式

1. 安装依赖

```bash
pip install -r requirements.txt
```

1. 设置环境变量

```powershell
$env:NEWAPI_API_KEY="你的API密钥"
$env:NEWAPI_BASE_URL="你的NewAPI地址/v1"

2. 运行项目

streamlit run app.py
