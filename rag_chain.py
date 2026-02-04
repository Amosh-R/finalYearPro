from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from vectorstore import load_vectorstore
from llm import load_llm

def get_rag_chain():

    db = load_vectorstore()
    retriever = db.as_retriever(search_kwargs={"k": 15})

    prompt = ChatPromptTemplate.from_template("""
You are an expert agricultural assistant.

Rules:
- Answer ONLY using the provided context.
- If the answer is not found, say:
  "இந்த ஆவணத்தில் இந்த தகவல் கிடைக்கவில்லை."
- Answer in clear Tamil.
- Use bullet points or steps.

Context:
{context}

Question:
{question}

Final Answer:
""")

    llm = load_llm()

    rag_chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | llm
    )

    return rag_chain


# ✅ ADD THIS
def ask_rag(query: str):
    chain = get_rag_chain()
    return chain.invoke(query).content
