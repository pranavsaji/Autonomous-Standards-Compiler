from __future__ import annotations
from typing import List
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings

def build_retriever(text: str, chunk_size=1800, chunk_overlap=200, k=6):
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    docs = splitter.create_documents([text])
    vs = Chroma.from_documents(docs, OpenAIEmbeddings())
    retriever = vs.as_retriever(search_kwargs={"k": k})
    return retriever

def get_context(retriever, queries: List[str]) -> str:
    seen, ctx = set(), []
    for q in queries:
        for d in retriever.get_relevant_documents(q):
            if d.page_content not in seen:
                seen.add(d.page_content)
                ctx.append(d.page_content)
    return "\n\n".join(ctx[:20])  # cap context
