# AI论文助手项目（面向Agent实习）

## 项目目标

开发一个基于大语言模型（LLM）的论文智能助手，实现：

- 上传PDF论文
- 自动提取论文内容
- 自动生成论文摘要
- 针对论文内容进行问答
- （进阶）基于RAG实现高质量检索问答

---

# 项目最终效果

用户上传论文：

```
Attention Is All You Need.pdf
```

系统自动生成：

- 论文摘要
- 研究问题
- 核心创新点
- 方法介绍

用户继续提问：

```
Transformer解决了什么问题？
```

系统返回：

```
Transformer通过Self-Attention机制解决了RNN难以并行训练的问题。
```

---

# 技术栈

## 基础版

- Python
- Streamlit
- OpenAI API（或兼容API）
- PyPDF

## 进阶版

- LangChain
- ChromaDB
- Embedding模型
- RAG

---

# 项目结构

```text
paper-assistant/

├── app.py
├── pdf_utils.py
├── llm.py
├── requirements.txt
├── README.md
└── data/
```

---

# 第一阶段：PDF解析

## 学习目标

掌握：

- Python文件处理
- PDF文本提取

---

## 安装依赖

```bash
pip install pypdf
```

---

## 实现内容

读取PDF：

```python
from pypdf import PdfReader

reader = PdfReader("paper.pdf")

text = ""

for page in reader.pages:
    text += page.extract_text()
```

---

## 输出结果

获得完整论文文本：

```text
Introduction...
Transformer is...
```

---

# 第二阶段：接入大模型

## 学习目标

掌握：

- API调用
- Prompt编写
- LLM基本使用

---

## 安装依赖

```bash
pip install openai
```

---

## 实现内容

调用模型：

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY"
)

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "user",
            "content": f"总结下面论文：{text}"
        }
    ]
)
```

---

## 输出结果

自动生成：

- 论文摘要
- 创新点
- 方法介绍

---

# 第三阶段：构建Web界面

## 学习目标

掌握：

- Streamlit基础开发
- 文件上传

---

## 安装依赖

```bash
pip install streamlit
```

---

## 实现内容

文件上传：

```python
import streamlit as st

uploaded_file = st.file_uploader(
    "上传论文",
    type=["pdf"]
)
```

---

## 启动项目

```bash
streamlit run app.py
```

---

## 输出结果

浏览器界面：

```text
上传论文

[选择文件]
```

---

# 第四阶段：实现论文问答

## 学习目标

掌握：

- Prompt设计
- 上下文构造

---

## 实现内容

用户输入问题：

```python
question = st.text_input("请输入问题")
```

构造Prompt：

```python
prompt = f"""
论文内容：

{text}

问题：

{question}
"""
```

发送给模型：

```python
response = client.chat.completions.create(...)
```

---

## 输出结果

```text
用户：
Transformer有什么创新？

系统：
提出Self-Attention机制替代RNN结构。
```

---

# 第五阶段：升级为RAG系统

## 为什么升级

问题：

```text
论文太长

Token超限

回答不准确
```

解决方案：

```text
RAG
(Retrieval-Augmented Generation)
```

---

# RAG架构

```text
PDF

↓

文本切块

↓

Embedding

↓

向量数据库

↓

用户提问

↓

向量检索

↓

相关内容

↓

LLM回答
```

---

## 安装依赖

```bash
pip install langchain
pip install chromadb
```

---

## 实现内容

### 文本切块

```python
from langchain.text_splitter import RecursiveCharacterTextSplitter
```

---

### Embedding

```python
from langchain_openai import OpenAIEmbeddings
```

---

### 向量存储

```python
from langchain.vectorstores import Chroma
```

---

### 检索

```python
retriever = vectorstore.as_retriever()
```

---

### 问答

```python
docs = retriever.get_relevant_documents(question)
```

将检索结果交给LLM回答。

---

# 项目进阶方向

## V1

论文自动总结

---

## V2

论文问答

---

## V3

RAG问答

---

## V4

多论文知识库

支持：

```text
上传10篇论文

统一检索

统一问答
```

---

## V5

Agent版本

增加：

- 论文搜索Agent
- 总结Agent
- 分析Agent

流程：

```text
用户问题

↓

Planner Agent

↓

Search Agent

↓

Summary Agent

↓

最终答案
```

---

# 简历描述（可直接使用）

## AI论文助手

技术栈：

Python、Streamlit、OpenAI API、LangChain、ChromaDB

项目描述：

基于大语言模型构建论文智能问答系统，实现PDF解析、论文摘要生成和论文内容问答功能。

个人贡献：

- 实现PDF文本解析与预处理
- 调用LLM完成论文自动总结
- 基于RAG实现向量检索增强问答
- 使用Streamlit开发Web交互界面

项目成果：

- 支持论文自动摘要生成
- 支持论文知识问答
- 提升长文本场景下的回答准确率

---

# 学习路线（7天）

## Day1

Python文件处理 + PDF解析

---

## Day2

OpenAI API调用

---

## Day3

论文自动总结

---

## Day4

Streamlit界面开发

---

## Day5

实现论文问答

---

## Day6

学习RAG原理

---

## Day7

接入LangChain + ChromaDB

完成第一版AI论文助手