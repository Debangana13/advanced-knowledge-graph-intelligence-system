"""
Advanced Knowledge Graph Intelligence System
Main execution module for intelligent data processing and pipeline initialization
"""

from src.knowledge_graph.logger.logging import logger
from src.knowledge_graph.exception.exception import KGException
from src.knowledge_graph.pipeline.stage_1 import DataIngestionTrainingPipeline
from src.knowledge_graph.pipeline.stage_2 import DataTransformationTrainingPipeline
from src.knowledge_graph.pipeline.stage_3 import DataEmbeddingPipeline
import sys

def execute_intelligent_pipeline():
    """
    Execute the complete advanced knowledge graph processing pipeline
    """
    try:
        logger.info("=" * 60)
        logger.info("🚀 INITIALIZING ADVANCED KNOWLEDGE GRAPH INTELLIGENCE SYSTEM")
        logger.info("=" * 60)
        
        # Phase 1: Intelligent Data Ingestion
        PHASE_NAME = "Intelligent Data Ingestion"
        logger.info(f"📊 Phase 1: Executing {PHASE_NAME}...")
        ingestion_pipeline = DataIngestionTrainingPipeline()
        ingestion_pipeline.initiate_data_ingestion()
        logger.info(f"✅ {PHASE_NAME} Completed Successfully")
        
        # Phase 2: Advanced Data Transformation
        PHASE_NAME = "Advanced Data Transformation"
        logger.info(f"🔄 Phase 2: Executing {PHASE_NAME}...")
        transformation_pipeline = DataTransformationTrainingPipeline()
        transformation_pipeline.initiate_data_transformation()
        logger.info(f"✅ {PHASE_NAME} Completed Successfully")
        
        # Phase 3: Intelligent Data Embedding
        PHASE_NAME = "Intelligent Data Embedding"
        logger.info(f"🧠 Phase 3: Executing {PHASE_NAME}...")
        embedding_pipeline = DataEmbeddingPipeline()
        embedding_pipeline.initiate_data_embedding()
        logger.info(f"✅ {PHASE_NAME} Completed Successfully")
        
        logger.info("=" * 60)
        logger.info("🎉 ADVANCED KNOWLEDGE GRAPH INTELLIGENCE SYSTEM EXECUTION COMPLETED")
        logger.info("=" * 60)
        
    except Exception as e:
        logger.error(f"❌ System execution failed: {str(e)}")
        raise KGException(e, sys)

if __name__ == "__main__":
    execute_intelligent_pipeline()
