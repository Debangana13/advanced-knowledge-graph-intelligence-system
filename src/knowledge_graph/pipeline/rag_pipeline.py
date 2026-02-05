import os
import faiss
from neo4j import GraphDatabase
from sentence_transformers import SentenceTransformer

from langchain_groq import ChatGroq

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
import spacy

from src.knowledge_graph.components.data_retriever import HybridRetriever
from src.knowledge_graph.config.configuration import ConfigManager
from src.knowledge_graph.logger.logging import logger
from src.knowledge_graph.utils.common import read_json
from dotenv import load_dotenv
load_dotenv()

class RAGPipeline:
        @staticmethod
        def get_intelligent_chain():
            # 1. Load System Configuration
            config = ConfigManager().get_rag_pipeline_config()

            # 2. Initialize Core Components
            # Advanced embedding model for semantic understanding
            embedder = SentenceTransformer('all-MiniLM-L6-v2') 

            # Load vector index for similarity search
            index = faiss.read_index(config.faiss.index_path)
            metadata = read_json(config.faiss.metadata_path)
                
            # Establish graph database connection
            graph = GraphDatabase.driver(
                os.getenv("NEO_4J_URI"),
                auth=(config.neo4j.username, os.getenv("PASSWORD"))
            )

            # Load NLP model for entity recognition
            nlp = spacy.load("en_core_web_sm")

            # 3. Initialize Advanced Retrieval System
            retriever = HybridRetriever(
                vector_index=index,
                vector_metadata=metadata,
                embedder=embedder,
                graph=graph,
                nlp=nlp,
                top_k_vector= config.faiss.top_k,
                top_k_graph= 5
            )
            logger.info("Language Model initialized successfully")
            llm = ChatGroq(
                model=config.llm.model,
                groq_api_key=os.getenv("GROQ_API_KEY"),
                temperature=config.llm.temperature,
                max_tokens=config.llm.max_tokens
                )

            # 5. Design Intelligent Prompt Template
            intelligent_template = """You are an advanced AI assistant with access to a knowledge graph database.
            When provided with context from the database, use it to deliver comprehensive and accurate answers.
            Always reference the database as 'my knowledge base'.
            If no relevant context is found, provide a general overview and conclude with 'As an AI assistant, I don't have this information in my knowledge base'.
            
            Database Context:
            {context}

            User Question: {question}
            """
            prompt = ChatPromptTemplate.from_template(intelligent_template)

            # 6. Build Intelligent Processing Chain
            context_retrieval = RunnableParallel(
            {"context": retriever, "question": RunnablePassthrough()}
            )

            response_generator = (
            prompt 
            | llm 
            | StrOutputParser()
            )

        # 7. Create Comprehensive Response Pipeline
            intelligent_chain = (
            context_retrieval
            |  RunnableParallel({
                "result": response_generator,          # Generated Answer
                "source_documents": lambda x: x["context"] # Source References
            })
            )
            logger.info("Intelligent RAG Chain deployed successfully")
            return intelligent_chain