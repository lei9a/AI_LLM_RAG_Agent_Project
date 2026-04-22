import hashlib
import os

from langchain_core.documents import Document

from utils.logger_handle import logger
from langchain_community.document_loaders import PyPDFLoader ,TextLoader
#获取文件MD5
def get_file_md5_hex(file_path:str):
    #判断文件是否存在
    if not os.path.exists(file_path):
        logger.error(f"[md5计算]文件不存在:{file_path}")
        return None
    #路径是否是文件
    if not os.path.isfile(file_path):
        logger.error(f"[md5计算]该路径不是文件:{file_path}")

    #计算文件MD5，先分片在计算，避免内存溢出
    md5_obj=hashlib.md5()
    chunk_size=4096
    try:
        with open(file_path,'rb') as f: #rb读取二进制文件
            while chunk:=f.read(chunk_size):
                md5_obj.update(chunk)

                """"
                chunk:=f.read(chunk.size)
                ==
                chunk=f.read(chunk.size)
                while chunk
                    md5.upadata(chunk)
                    chunk=f.read(chunk.size)
                """
            md5_hex = md5_obj.hexdigest()
            return md5_hex
    except Exception as e:
        logger.error(f"[get_file_md5_hex]文件计算失败:{file_path},{str(e)}")
        return  None

def listdir_with_allowed_type(path:str,allowed_type:tuple[str]):#判断文件夹下的文件类型被允许的文件
    file=[]
    if not os.path.isdir(path):
        logger.error(f"[listdir_with_allowed_type]该路径不是文件夹:{path}")
        return allowed_type

    for f in os.listdir(path):
        if f.endswith(allowed_type):
            file.append(os.path.join(path,f))
    return tuple(file)
#读取pdf文件
def pdf_loader(file_path:str,password:str=None)-> list[Document]:
    return PyPDFLoader(file_path,password).load()
#读取text文件
def txt_loader(file_path:str)-> list[Document]:
    return TextLoader(file_path, encoding="utf-8").load()
