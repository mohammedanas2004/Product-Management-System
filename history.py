from pymongo import MongoClient
from langchain_core.chat_history import BaseChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage
client = MongoClient("mongodb://localhost:27017")
db = client["document_chatbot"]
collection = db["sessions"]
class MongoHistory(BaseChatMessageHistory):
    def __init__(self, session_id: str):
        self.session_id = session_id

    @property
    def messages(self):
        document = collection.find_one({"session_id": self.session_id})
        if not document:
          return []
        history = []
        for msg in document["history"]:
            if msg["type"] == "human":
                history.append(HumanMessage(content=msg["content"]))
            else:
                history.append(AIMessage(content=msg["content"]))
        return history
    def add_messages(self, messages):
        history = []
        for message in messages: 
            if isinstance(message, HumanMessage):
                history.append({"type": "human","content": message.content})
            elif isinstance(message, AIMessage):
                history.append({ "type": "ai","content": message.content})
        collection.update_one({"session_id": self.session_id},{"$push": { "history": {"$each": history}}},upsert=True)
           
    def clear(self):
        collection.delete_one( {"session_id": self.session_id})
def get_session_history(session_id: str):
     return MongoHistory(session_id)