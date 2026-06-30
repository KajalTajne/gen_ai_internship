from langchain_community.document_loaders import TextLoader
from langchain_core.documents import Document
from langchain.embeddings import init_embeddings
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
import os
import shutil

if os.path.exists("./knowledge_base"):
    shutil.rmtree("./knowledge_base")
    
# load all the keys from .env file
load_dotenv()

def load_text_files():
    folder = "data"

    # create a loader
    #loader = PyMuPDFLoader(file_path=file)
    
    # read the pages
    #pages = loader.load()

    # collect all the contents in Document format
    documents = []

    # read all the pages and convert them into documents
    id = 1
    for filename in os.listdir(folder):
        if filename.endswith(".txt"):
            file_path=os.path.join(folder,filename)
            loader=TextLoader(file_path,encoding="utf-8")
            pages=loader.load()

            for page in pages:
                documents.append(
                Document(page_content=page.page_content, id=id)
        )
        id += 1

    return documents


def create_knowledge_base():
    # create an embeddings object
    embed_model = init_embeddings(
    model="text-embedding-nomic-embed-text-v1.5-embedding",
    provider="openai",
    base_url="http://127.0.0.1:1234/v1",
    api_key="not-needed",
    check_embedding_ctx_length=False
    )
    # ollama_embeddings = OllamaEmbeddings(model="llama3.1")

    # read the contents of the required file
    print("reading the data from file")
    documents = load_text_files()
    #print(documents)

    # create a splitter to split the data
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, chunk_overlap=200
    )

    # split the data into smaller chunks    
    chunks = splitter.split_documents(documents)

    # create vector store
    print(f"building the vector store")
    vector_store = Chroma(
        collection_name="my_collection",
        persist_directory="./knowledge_base",
        embedding_function=embed_model
    )

    # add the chunks to the vector store
    print("adding the chunks")
    vector_store.add_documents(chunks)

create_knowledge_base()

def test_knowledge_base():
    # create an embeddings object
    embed_model = init_embeddings(
    model="text-embedding-nomic-embed-text-v1.5-embedding",
    provider="openai",
    base_url="http://127.0.0.1:1234/v1",
    api_key="not-needed",
    check_embedding_ctx_length=False
    )
        
    # load the chroma database
    vector_store = Chroma(
        collection_name="my_collection",
        persist_directory="./knowledge_base",
        embedding_function=embed_model
    )

    # find anything related to java
    #similar_documents = vector_store.search(
     #   "java", 
      #  search_type="similarity",
      #  k=5
    #)
   # print(similar_documents)


test_knowledge_base() 