from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import FakeEmbeddings
from ingestion import load_docs

embedding = FakeEmbeddings(size=128)

# create DB only when needed
def get_db():
    docs = load_docs()
    return Chroma.from_documents(docs, embedding)

def retrieve(query):
    db = get_db()
    retriever = db.as_retriever()
    docs = retriever.get_relevant_documents(query)

    return " ".join([d.page_content for d in docs])