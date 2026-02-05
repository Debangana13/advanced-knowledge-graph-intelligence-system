import chainlit as cl
import asyncio
from src.knowledge_graph.pipeline.rag_pipeline import RAGPipeline

# --- System Initialization ---
@cl.on_chat_start
async def initialize_system():
    startup_msg = cl.Message(content="🚀 Initializing Advanced Knowledge Graph Intelligence System...")
    await startup_msg.send()

    try:
        # Initialize the intelligent processing chain
        intelligent_chain = RAGPipeline.get_intelligent_chain()
        cl.user_session.set("intelligent_chain", intelligent_chain)
        
        startup_msg.content = """
        # 🧠 Welcome to Your Advanced Knowledge Graph Intelligence System!
        I am now connected to your Neo4j Graph Database and Vector Search Engine.
        Ready to provide intelligent responses based on your knowledge base.
        """
        await startup_msg.update()

    except Exception as e:
        startup_msg.content = f"❌ System initialization failed: {str(e)}"
        await startup_msg.update()

# --- Intelligent Query Processing ---
@cl.on_message
async def process_query(message: cl.Message):
    intelligent_chain = cl.user_session.get("intelligent_chain")

    if not intelligent_chain:
        await cl.Message(content="⚠️ Session expired. Please restart the system.").send()
        return

    # --- Advanced Processing Visualization ---
    async with cl.Step(name="Intelligence Engine", type="run") as processing_step:
        
        try:
            # Execute intelligent query processing
            response = await intelligent_chain.ainvoke(message.content)
            
            # Extract response components
            answer_content = ""
            source_references = []
            
            # Process structured response
            if isinstance(response, dict):
                answer_content = response.get("result") or response.get("output") or str(response)
                source_references = response.get("source_documents", [])
            else:
                answer_content = str(response)

            # Update processing status
            processing_step.output = "✅ Intelligence Processing Complete"

        except Exception as e:
            processing_step.output = f"❌ Processing Error: {str(e)}"
            await cl.Message(content=f"⚠️ System Error: {str(e)}").send()
            return

    # --- Enhanced Response Display ---
    intelligence_metrics = ""
    
    if source_references:
        intelligence_metrics = f"""
        

---
        **🎯 Confidence Level:** High 🟢
        **📚 Evidence Sources:** {len(source_references)} document(s) found
        """
        # Display source references
        intelligence_metrics += "\n**Source References:**"
        for doc in source_references[:3]:
            # Extract metadata safely
            doc_metadata = getattr(doc, 'metadata', {})
            source_file = doc_metadata.get('source', 'Unknown Document').split('/')[-1]
            page_number = doc_metadata.get('page', '1')
            intelligence_metrics += f"\n- `{source_file}` (Page {page_number})"
            
    elif isinstance(response, str):
         # Handle string-only responses
         pass 
    else:
        intelligence_metrics = "\n\n---\n**🎯 Confidence Level:** Low 🔴 (No relevant knowledge base entries found)"

    # Deliver final intelligent response
    await cl.Message(content=answer_content + intelligence_metrics).send()