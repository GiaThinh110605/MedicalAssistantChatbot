from langchain_core.retrievers import BaseRetriever
from langchain_google_genai import GoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from logger import logger
from modules.llm import get_llm_chain
from typing import List, Optional
from fastapi import APIRouter
import os
from fastapi import Form
from fastapi.responses import JSONResponse
from pinecone import Pinecone
from pydantic import Field
from langchain_core.documents import Document

router = APIRouter()

@router.post("/ask/")
async def ask_question(question: str=Form(...)):
    try:
        logger.info("Received question")
        pc=Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        index=pc.Index(os.environ.get("PINECONE_INDEX_NAME"))
        embed_model = GoogleGenerativeAIEmbeddings(
            model="gemini-embedding-2-preview",
            output_dimensionality=768
        )
        embedded_query=embed_model.embed_query(question)
        res = index.query(vector=embedded_query, top_k=15, include_metadata=True)
        docs = [
            Document(
                page_content=match['metadata'].get("text", ""),\
                metadata=match["metadata"]
            ) for match in res["matches"]
        ]
        class SimpleRetriever(BaseRetriever):
            documents: List[Document]

            def _get_relevant_documents(self, query: str) -> List[Document]:
                return self.documents
        retriever = SimpleRetriever(documents=docs)
        chain=get_llm_chain(retriever)
        result=chain.invoke(question)
        logger.info("Query is successful")
        return JSONResponse(status_code=200, content={"answer": result})
    except Exception as e:
        logger.exception("Error during question answering")
        return JSONResponse(status_code=500, content={"error": str(e)})