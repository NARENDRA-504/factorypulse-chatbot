##this file loads the pdf, splits it, creates embeddings and stores in vector database


from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS




#step 1: load the pdf
loader = PyPDFLoader("data/FactoryPulse public client Knowledge.pdf")
documents=loader.load()

#step 2: split the pdf into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000, 
    chunk_overlap=200
)

chunks = text_splitter.split_documents(documents)

print(f"Number of chunks created: {len(chunks)}")

#step 3: create the embedding model

embeddings=HuggingFaceEmbeddings(
    	model_name="sentence-transformers/all-MiniLM-L6-V2"
)

#step 4: create the FAISSvector database.

vectorstore=FAISS.from_documents(
    chunks, embeddings
)

#step 5: save the vector database to disk
vectorstore.save_local("vectorstore")

print("Vector database created successfully.")