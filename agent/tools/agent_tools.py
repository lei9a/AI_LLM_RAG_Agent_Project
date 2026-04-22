import os
import random
from langchain_core.tools import tool
from utils.config_handle import agent_conf
from utils.logger_handle import logger
from utils.path_tool import get_ads_path
from rag.rag_service import RagSummarizeService
rag = RagSummarizeService()
external_data={}
@tool(description="从向量库检索参考资料")
def rag_summarize(query: str) -> str:
    """
    根据给定的问题，返回一个总结。
    """
    return rag.rag_summarize(query)
#TODO 获取天气信息
@tool(description="获取指定城市的天气")
def get_weather(city: str) -> str:
    """
    根据给定的城市名称，返回天气信息。
    """
    return f"城市{city}天气为晴天，气温20摄氏度，空气湿度为60%，南东风微风，AQI21,最近6小时降雨概率为5%。"
@tool(description="获取用户当前位置")
def get_user_location()->str:
    return random.choice(["北京","上海","广州","深圳"])

@tool(description="获取用户ID")
def get_user_id()->str:
    return random.choice(["1001","1002","1003","1004"])

@tool(description="获取当前月份，以字符串返回")
def get_current_month()->str:
    return random.choice(["1","2","3","4","5","6","7","8","9","10","11","12"])+"月"

def generate_external_data():
    """
    {"uer_id":
        {"month":{"特征":"XXXXX"}},
        {"month":{"特征":"XXXXX"}},
        {"month":{"特征":"XXXXX"}},
    }
    :return:
    """
    if not external_data:
        external_data_path  = get_ads_path(agent_conf["external_data_path"])
        if not os.path.exists(external_data_path):
            raise FileNotFoundError(f"{external_data_path}文件不存在")
        with open(external_data_path,"r",encoding="utf-8") as f:
            for line in f.readlines()[1:]:
                arr:list[str] = line.strip().split(",")
                user_id=arr[0].replace('"',"")
                feature=arr[1].replace('"',"")
                efficiency=arr[2].replace('"',"")
                comsumable=arr[3].replace('"',"")
                comparison:str=arr[4].replace('"',"")
                time:str=arr[5].replace('"',"")
                if user_id not in external_data:
                    external_data[user_id]={}
                if time not in external_data[user_id]:
                    external_data[user_id][time]={
                        "特征":feature,
                        "效率":efficiency,
                        "耗材":comsumable,
                        "对比":comparison,
                    }

@tool(description="从外部系统中指定用户id和月份，返回对应的信息，以纯字符串形式，如果没有就返回空字符串")
def fetch_external_data(user_id:str,month:str)->str:
    """
    根据给定的用户id和月份，返回外部数据。
    """
    generate_external_data()
    try:
        return external_data[user_id][month]
    except KeyError:
        logger.warning(f"[fetch_external_data]用户{user_id}在{month}月份没有数据")
        return ""
@tool(description="无入参，无返回值，调用时触发中间件用于调换提示词")
def file_context_for_report():

    """
    提示词切换，默认提示词是main，在提示词里面，模型检测到4. 【报告生成强约束】 若明确判断用户核心需求为生成 / 查询个人使用报告，需严格遵循「获取用户 ID→获取报告月份→调用 fill_context_for_report 工具→调用 fetch_external_data 工具」的固定执行流程，fill_context_for_report 为报告生成的必调用前置工具，未调用该工具禁止执行后续的 fetch_external_data 工具调用及报告生成操作。
    执行这个方法，执行后moniter检测到后将requests.runtime.context['report']=True
    @dynamic_prompt #每次生成提示词时执行,该注解方法用于转换注解
    :return:
    """
    return "工具file_context_for_report以调用"