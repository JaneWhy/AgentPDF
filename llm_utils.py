import os
from openai import OpenAI
client = OpenAI(
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL"),
)

def read_text_file(file_path: str) -> str:
    """Read the content of a text file and return it as a string."""
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def summarize_paper(paper_text:str)-> str:
    #先只取前六千个字符，避免论文太长
    short_text = paper_text[:6000]
    prompt = f"""
    你是一名计算机专业研究生，请帮我阅读下面的论文内容，并用中文总结。

    请按以下格式回答：

    1. 论文主要研究什么问题？
    2. 论文提出了什么方法？
    3. 论文的核心创新点是什么？
    4. 论文实验或结果说明了什么？
    5. 这篇论文对初学者来说最应该理解什么？

    论文内容如下：

    {short_text}
    """
    response = client.chat.completions.create(
        model="deepseek-v4-pro",
        messages=[{
            "role": "user",
            "content": prompt
        }]
    )
    return response.choices[0].message.content
