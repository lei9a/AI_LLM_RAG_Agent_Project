from abc import ABC, abstractmethod
from typing import Optional
from langchain_community.chat_models import ChatZhipuAI
from langchain_community.embeddings import ZhipuAIEmbeddings
from langchain_core.embeddings import Embeddings
from utils.config_handle import model_conf

class BaseModelFactory(ABC):
    @staticmethod
    @abstractmethod
    def generator()->Optional[Embeddings|ChatZhipuAI]:
        pass

class ChatModelFactory(BaseModelFactory):
    @staticmethod
    def generator()-> Optional[Embeddings|ChatZhipuAI]:
        zhipu_chat_model = ChatZhipuAI(
            api_key=model_conf["Api_Key"],
            model="glm-5",
            temperature=0.7
        )
        # deepseek_chat_model = ChatOllama(
        #     model="deepseek-r1:7b",
        #     temperature=0.7,
        #     timeout=300
        # )
        return zhipu_chat_model

class EmbaddingModelFactory(BaseModelFactory):
    @staticmethod
    def generator()->Optional[Embeddings|ChatZhipuAI]:
        embeddings_model = ZhipuAIEmbeddings(
            model="embedding-3",
            api_key=model_conf["Api_Key"],
        )
        return embeddings_model


chat_model = ChatModelFactory.generator()
embed_model = EmbaddingModelFactory.generator()
