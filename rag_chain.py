from langchain.chains import (create_history_aware_retriever, create_retrieval_chain)
from langchain.chains.combine_documents import (create_stuff_documents_chain)
from langchain_core.prompts import (ChatPromptTemplate,MessagesPlaceholder)
from langchain_core.runnables.history import RunnableWithMessageHistory
from history import get_session_history
from langchain_utils import get_llm, get_retriever

llm = get_llm()
retriever = get_retriever()
contextualize_prompt = ChatPromptTemplate.from_messages([("system", """Given the chat history and the latest user question,rewrite the question so it is a standalone question.Do NOT answer it.Only rewrite it if necessary."""),
        MessagesPlaceholder("chat_history"),("human", "{input}"),])
history_aware_retriever = create_history_aware_retriever(llm,retriever,contextualize_prompt,)
qa_prompt = ChatPromptTemplate.from_messages([("system","""You are a helpful AI assistant.Answer ONLY from the provided context.If the answer is not present in the context,say:"I couldn't find that information in the uploaded document."
Context:{context}""" ),
MessagesPlaceholder("chat_history"),("human", "{input}"),])
question_answer_chain = create_stuff_documents_chain(llm, qa_prompt,)
retrieval_chain = create_retrieval_chain(history_aware_retriever,question_answer_chain)
rag_chain = RunnableWithMessageHistory(retrieval_chain, get_session_history,input_messages_key="input", history_messages_key="chat_history",output_messages_key="answer")
    
   
    
   
    
