from utils.config_handle import prompts_conf
from utils.path_tool import get_ads_path
from utils.logger_handle import logger

def load_system_prompt():
    try:
        system_prompt_path = get_ads_path(prompts_conf["main_prompt_path"])
    except KeyError as e:
        logger.error(f"[load_system_prompt]配置文件不存在main_prompt_path配置:{str(e)}")
        raise e
    try:
        return open(system_prompt_path,"r",encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[load_system_prompt]解析文件出错:{system_prompt_path}")
        raise e

def load_rag_prompt():
    try:
        system_rag_path = get_ads_path(prompts_conf["rag_summarize_prompt_path"])
    except KeyError as e:
        logger.error(f"[load_rag_prompt]配置文件不存在rag_summarize_prompt_path配置:{str(e)}")
        raise e
    try:
        return open(system_rag_path,"r",encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[load_rag_prompt]解析文件出错:{system_rag_path}")
        raise e

def load_report_prompt():
    try:
        system_report_path = get_ads_path(prompts_conf["report_prompt_path"])
    except KeyError as e:
        logger.error(f"[load_report_prompt]配置文件不存在report_prompt_path配置:{str(e)}")
        raise e
    try:
        return open( system_report_path,"r",encoding="utf-8").read()
    except Exception as e:
        logger.error(f"[load_system_prompt]解析文件出错:{ system_report_path}")
        raise e
