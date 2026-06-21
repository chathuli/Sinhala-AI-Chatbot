"""
RAG (Retrieval-Augmented Generation) Module
Handles document loading, embedding, and retrieval using ChromaDB
"""

import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class SinhalaRAG:
    def __init__(self, data_dir="data", vectorstore_dir="vectorstore"):
        """Initialize RAG system with data directory and vector store"""
        self.data_dir = data_dir
        self.vectorstore_dir = vectorstore_dir
        self.vectorstore = None
        self.qa_chain = None
        
        # Initialize Gemini API
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key or api_key == "your_api_key_here":
            raise ValueError("Please set GEMINI_API_KEY in .env file")
        
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            google_api_key=api_key,
            temperature=0.7
        )
        
        # Initialize embeddings (multilingual model that supports Sinhala)
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/paraphrase-multilingual-mpnet-base-v2"
        )
    
    def load_documents(self):
        """Load documents from data directory"""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
            print(f"Created {self.data_dir} directory. Please add .txt files.")
            return []
        
        # Load all .txt files from data directory
        loader = DirectoryLoader(
            self.data_dir,
            glob="**/*.txt",
            loader_cls=TextLoader,
            loader_kwargs={'encoding': 'utf-8'}
        )
        
        try:
            documents = loader.load()
            print(f"Loaded {len(documents)} documents")
            return documents
        except Exception as e:
            print(f"Error loading documents: {e}")
            return []
    
    def create_vectorstore(self):
        """Create or load vector store from documents"""
        # Check if vectorstore already exists
        if os.path.exists(self.vectorstore_dir) and os.listdir(self.vectorstore_dir):
            print("Loading existing vector store...")
            self.vectorstore = Chroma(
                persist_directory=self.vectorstore_dir,
                embedding_function=self.embeddings
            )
            print("Vector store loaded successfully!")
            return
        
        # Load and process documents
        documents = self.load_documents()
        
        if not documents:
            print("No documents found. Please add .txt files to the data directory.")
            return
        
        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len
        )
        
        texts = text_splitter.split_documents(documents)
        print(f"Split into {len(texts)} chunks")
        
        # Create vector store
        print("Creating vector store... This may take a few minutes.")
        self.vectorstore = Chroma.from_documents(
            documents=texts,
            embedding=self.embeddings,
            persist_directory=self.vectorstore_dir
        )
        
        print("Vector store created and saved!")
    
    def setup_qa_chain(self):
        """Setup QA chain with retriever"""
        if self.vectorstore is None:
            self.create_vectorstore()
        
        if self.vectorstore is None:
            raise ValueError("Vector store not initialized. Please add documents first.")
        
        # Create retriever
        self.retriever = self.vectorstore.as_retriever(
            search_kwargs={"k": 3}  # Retrieve top 3 most relevant chunks
        )
        
        # Create prompt template
        template = """Use the following pieces of context to answer the question at the end. 
        If you don't know the answer, just say that you don't know, don't try to make up an answer.
        
        Context: {context}
        
        Question: {question}
        
        Answer:"""
        
        self.prompt = PromptTemplate(
            template=template,
            input_variables=["context", "question"]
        )
        
        print("QA chain ready!")
    
    def format_docs(self, docs):
        """Format retrieved documents into a single string"""
        return "\n\n".join([doc.page_content for doc in docs])
    
    def query(self, question, language="auto"):
        """Query the RAG system with a question"""
        if self.retriever is None:
            self.setup_qa_chain()
        
        # Add language context to the prompt
        language_instruction = {
            "si": "කරුණාකර සිංහලෙන් පිළිතුරු දෙන්න.",
            "ta": "தயவுசெய்து தமிழில் பதிலளிக்கவும்.",
            "en": "Please respond in English.",
            "auto": ""
        }
        
        instruction = language_instruction.get(language, "")
        full_question = f"{instruction}\n\n{question}" if instruction else question
        
        try:
            # Retrieve relevant documents
            docs = self.retriever.get_relevant_documents(full_question)
            context = self.format_docs(docs)
            
            # Create the chain
            chain = (
                {"context": lambda x: context, "question": RunnablePassthrough()}
                | self.prompt
                | self.llm
                | StrOutputParser()
            )
            
            # Get answer
            answer = chain.invoke(full_question)
            
            return {
                "answer": answer,
                "source_documents": docs
            }
        except Exception as e:
            return {
                "answer": f"Error: {str(e)}",
                "source_documents": []
            }

# Test function
if __name__ == "__main__":
    rag = SinhalaRAG()
    rag.create_vectorstore()
    
    # Test query
    result = rag.query("ශ්‍රී ලංකාව ගැන කියන්න", language="si")
    print("\nQuestion: ශ්‍රී ලංකාව ගැන කියන්න")
    print(f"Answer: {result['answer']}")
