import os.path
from typing import List
from langchain_chroma import Chroma  # 替代 from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils.path_tool import get_ads_path
from utils.file_handle import pdf_loader, txt_loader, listdir_with_allowed_type, get_file_md5_hex
from model.factory import embed_model
from utils.config_handle import chroma_conf
from utils.logger_handle import logger


class VectorStoreService:
    def __init__(self):
        self.vector_store = Chroma(
            collection_name=chroma_conf["collection_name"],
            embedding_function=embed_model,
            persist_directory=chroma_conf["persist_directory"]

        )

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chroma_conf["chunk_size"],
            chunk_overlap=chroma_conf["chunk_overlap"],
            separators=chroma_conf["separators"],
            length_function=len
        )

    # 配置检索返回的数目
    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={"k": chroma_conf["k"]})

    def load_document(self):
        """
            从数据文件里面读取数据
            1.计算MD5值
            2.匹配MD5值去重
            3.存入向量库

            """

        def check_hex(md5_for_check: str):
            if not os.path.exists(get_ads_path(chroma_conf["md5_hex_store"])):
                # 创建文件
                open(get_ads_path(chroma_conf["md5_hex_store"]), "w", encoding="utf-8").close()
                return False
            with open(get_ads_path(chroma_conf["md5_hex_store"]), "r", encoding="utf-8") as f:
                for line in f.readlines():
                    # 去除空白
                    line = line.strip()
                    if line == md5_for_check:
                        return True
                return False

        def save_md5(md5_for_check: str):
            with open(get_ads_path(chroma_conf["md5_hex_store"]), "a", encoding="utf-8") as f:
                f.write(md5_for_check + "\n")

        def get_file_documents(read_path: str):
            if read_path.endswith(".pdf"):
                return pdf_loader(read_path)
            elif read_path.endswith(".txt"):
                return txt_loader(read_path)
            else:
                raise Exception("不支持的文件类型")

        def batch_add_documents(documents: List[Document], batch_size: int = 50):
            """分批添加文档到向量库，避免超过API限制"""
            total = len(documents)
            for i in range(0, total, batch_size):
                batch = documents[i:i + batch_size]
                try:
                    self.vector_store.add_documents(batch)
                    logger.info(f"[batch_add_documents]批次添加成功: {i + 1}-{min(i + batch_size, total)}/{total}")
                except Exception as e:
                    logger.error(
                        f"[batch_add_documents]批次添加失败: {i + 1}-{min(i + batch_size, total)}, 错误: {str(e)}")
                    raise

        allowed_file_path = listdir_with_allowed_type(
            get_ads_path(chroma_conf["data_path"]),
            tuple(chroma_conf["allow_knowledge_file_type"])
        )
        for path in allowed_file_path:
            # 获取MD5值
            md5_hex = get_file_md5_hex(path)
            if check_hex(md5_hex):
                logger.info(f"[load_document]文件已存在知识库，跳过:{path}")
                continue
            try:
                documents: list[Document] = get_file_documents(path)
                if not documents:
                    logger.error(f"[load_document]文件为空:{path}")
                    continue
                split_document: list[Document] = self.splitter.split_documents(documents)
                if not split_document:
                    logger.error(f"[load_document]文件分片为空,无有效内容:{path}")
                    continue

                # 将文档分批添加到向量库
                batch_add_documents(split_document, batch_size=50)

                logger.info(f"[load_document]文件分片成功:{path}，共{len(split_document)}个分片")
                # 保存MD5值
                save_md5(md5_hex)
                logger.info(f"[load_document]文件添加成功:{path}")
            except Exception as e:
                # exc_info=Ture 记录详细的代码出错
                logger.error(f"[load_document]文件处理失败:{path},{str(e)}", exc_info=True)


if __name__ == '__main__':
    vs = VectorStoreService()
    vs.load_document()
    retriever = vs.get_retriever()
    invoke = retriever.invoke("迷路")
    for r in invoke:
        print(r.page_content)
        print("___" * 30)
