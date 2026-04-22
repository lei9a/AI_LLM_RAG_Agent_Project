from typing import Callable

from langchain.agents import AgentState
from langchain.agents.middleware import wrap_tool_call, before_model, dynamic_prompt, ModelRequest
from langchain_core.messages import content
from utils.prompt_loader import load_report_prompt,load_system_prompt
from langgraph.prebuilt.tool_node import ToolCallRequest
from langgraph.runtime import Runtime
from langgraph_sdk.schema import Command

from utils.logger_handle import logger


# 工具调用中间件,request里面封装了工具调用信息
@wrap_tool_call
def monitor_tool(
    #请求数据封装
    requests:ToolCallRequest,
    #执行函数
    handler:Callable[[ToolCallRequest], ToolCallRequest|Command])-> ToolCallRequest | Command:
    logger.info(f"[monitor_tool]执行工具:{requests.tool_call['name']}")
    logger.info(f"[monitor_tool]传入参数:{requests.tool_call['args']}")
    try:
        result=handler(requests)
        logger.info(f"[monitor_tool]工具{requests.tool_call['name']}调用成功,参数为{requests.tool_call['args']}")
        if requests.tool_call['name']=="file_context_for_report":
            requests.runtime.context['report']=True
        return result
    except Exception as e:
        logger.error(f"[monitor_tool]工具{requests.tool_call['name']}调用失败:{str(e)}")
        raise e


@before_model
def log_before(
        state: AgentState,  # agent全状态记录
        runtime: Runtime  # 记录整个执行工程的上下文信息
):
    logger.info(f"[log_before]开始执行任务:带有{len(state['messages'])}条消息")

    last_message = state['messages'][-1]
    message_type = type(last_message).__name__
    message_content = last_message.content.strip() if isinstance(last_message.content, str) else str(
        last_message.content)
    logger.debug(f"[log_before]{message_type}当前消息:{message_content}")
    return None


@dynamic_prompt #每次生成提示词时执行
def report_prompt_switch(request:ModelRequest): #动态切换提示词
    is_report = request.runtime.context.get("report", False)
    if is_report:
        return load_report_prompt()
    return load_system_prompt()