import os
import shutil

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

DB_PATH = "app/db/chroma_db"

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def create_vectorstore(documents,collection_name):  #here collection name means we create a folder of file name so when new file upload old will delete so it avoid [WinError 32]

    try:

        # Delete old DB
        # if os.path.exists(DB_PATH):
        #
        #     shutil.rmtree(DB_PATH)

        # Create fresh DB
        vectorstore = Chroma.from_documents(

            documents=documents,

            embedding=embedding_model,

            persist_directory=DB_PATH,

            collection_name = collection_name
        )

        return vectorstore

    except Exception as e:

        raise Exception(
            f"Vector DB creation failed: {str(e)}"
        )