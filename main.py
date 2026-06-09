from pdf_utils import extract_text_from_pdf
from llm_utils import summarize_paper


def save_text_to_file(text: str, output_path: str) -> None:
    """保存普通文本文件。"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


def save_summary_to_markdown(summary: str, output_path: str) -> None:
    """保存论文总结为 Markdown 文件。"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("# 论文总结\n\n")
        f.write(summary)


if __name__ == "__main__":
    pdf_path = "data/example.pdf"
    text_output_path = "data/paper_text.txt"
    summary_output_path = "data/paper_summary.md"

    print("正在解析 PDF...")
    paper_text = extract_text_from_pdf(pdf_path)
    save_text_to_file(paper_text, text_output_path)
    print(f"PDF 文本已保存到：{text_output_path}")

    print("正在调用大模型生成论文总结...")
    summary = summarize_paper(paper_text)
    save_summary_to_markdown(summary, summary_output_path)
    print(f"论文总结已保存到：{summary_output_path}")