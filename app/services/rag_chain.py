from langchain_chroma import Chroma

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_core.output_parsers import (
    StrOutputParser
)

from langchain_core.chat_history import (
    InMemoryChatMessageHistory
)

from langchain_core.runnables.history import (
    RunnableWithMessageHistory
)

from app.services.vector_store_services import (
    embedding_model,
    DB_PATH
)

from app.services.llm_services import llm

# -----------------------------
# Session Store
# -----------------------------

store = {}

# -----------------------------
# Session History
# -----------------------------

def get_session_history(session_id: str):

    if session_id not in store:

        store[session_id] = (
            InMemoryChatMessageHistory()
        )

    return store[session_id]

# -----------------------------
# Prompt
# -----------------------------

prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
You are a helpful Financial AI assistant.

Answer based on provided context. dont suggest any buy sell recommendation you dont have permission to do that .
for live prices you can search on internet and return current prices ,Nav etc   

Context:
{context}
"""
    ),

    MessagesPlaceholder(
        variable_name="history"
    ),

    (
        "human",
        "{question}"
    )
])

# -----------------------------
# Base Chain
# -----------------------------

base_chain = (
    prompt
    | llm
    | StrOutputParser()
)

# -----------------------------
# Conversational Chain
# -----------------------------

conversation_chain = RunnableWithMessageHistory(

    base_chain,

    get_session_history,

    input_messages_key="question",

    history_messages_key="history"
)

# -----------------------------
# Main Function
# -----------------------------

def get_answer(question: str, session_id: str,collection_name: str):

    try:

        vectorstore = Chroma(
            persist_directory=DB_PATH,
            embedding_function=embedding_model,
            collection_name = collection_name
        )

        retriever = vectorstore.as_retriever()

        docs = retriever.invoke(question)

        context = "\n\n".join([
            doc.page_content
            for doc in docs
        ])

        response = conversation_chain.invoke(

            {
                "question": question,
                "context": context
            },

            config={
                "configurable": {
                    "session_id": session_id
                }
            }
        )

        return response

    except Exception as e:

        raise Exception(
            f"RAG failed: {str(e)}"
        )