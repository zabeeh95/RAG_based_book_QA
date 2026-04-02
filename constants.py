
# EMBEDDINGS MODEL
##################################################################################################################
# EMBEDDINGS_MODEL = "BAAI/bge-base-en-v1.5"
EMBEDDINGS_MODEL = "BAAI/bge-large-en-v1.5"



# RANKING MODEL
##################################################################################################################
RANKING_MODEL = "BAAI/bge-reranker-base"
# RANKING_MODEL =  "BAAI/bge-reranker-large"



# LLM
##################################################################################################################
#  for rewriting query only
SMALL_LLM = "llama3.2:1b"


# LARGE_LLM="qwen3.5:latest"
LARGE_LLM = "mistral:latest"
# LARGE_LLM="llama3.2:1b",


# PROMPT
#####################################################################################################################
def prompt_for_LLM(context, query):
    return f"""
            You are a  book assistant.
            
            Answer ONLY using the provided context.
            
            Context:
            {context}
            
            Question:
            {query}
            
            Answer: """
