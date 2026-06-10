import streamlit as st

from pdf_utils import extract_text_from_pdf 
from llm_utils import summarize_paper

st.title("AI 论文助手")
uploaded_file = st.file_uploader("请上传一篇论文（PDF格式）", type=["pdf"])

if uploaded_file is not None:
    st.success("PDF上传成功")
    if st.button("生成论文总结"):
        with st.spinner("正在解析PDF..."):
            paper_text = extract_text_from_pdf(uploaded_file)
        if not paper_text.strip():
            st.error("无法从PDF中提取文本，请确保PDF文件有效且包含可提取的文本内容。")
            st.stop()
        with st.expander("论文内容预览"):
            st.text(paper_text[:1000] + "...")
        st.info("PDF解析完成，正在调用大模型生成总结...")
        with st.spinner("正在生成论文总结……"):
            summary = summarize_paper(paper_text)
        st.subheader("论文总结")
        st.markdown(summary)
        st.download_button("下载总结", data=summary, file_name="paper_summary.md",mime="text/markdown")