from langchain_community.document_loaders import  PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

#Function to load pdf and text splitting

def load_and_split_pdf(file_path : str):
    try:
        loader = PyPDFLoader(file_path)
        documents = loader.load()

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap = 200
        )

        chunks = splitter.split_documents(documents)

        return  chunks
    except Exception as e:
        raise Exception(f"PDF Processing Failed: {e}")
