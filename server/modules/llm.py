from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

def get_llm_chain(retriver):
    llm = ChatGoogleGenerativeAI(
        google_api_key=GOOGLE_API_KEY,
        model="gemini-2.5-flash"
    )
    prompt=PromptTemplate(
        template="""You are a medical assistant AI. Use the following pieces of retrieved context to answer the question. If you don't know the answer, just say you don't know. Keep the answer concise and clear.

                **Context:** {context}

                **Question:** {question}

                **Answer:**
                - Respond in a calm, factual, and respectful tone.
                - Use simple explanations when needed
                - If the context does not contain the answer, say: I'm sorry, but I couldn't find relevant information to answer your question.
                - Do not make up facts.
                - Do not give medical advice or diagnoses.
                """,
        input_variables=["context", "question"]
    )
    # LCEL approach
    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)
    
    chain = (
        {
            "context": retriver | format_docs,
            "question": RunnablePassthrough()
        }
        | prompt
        | llm
        | StrOutputParser()
    )
    return chain
