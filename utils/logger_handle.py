import logging
import os
from datetime import datetime

from utils.path_tool import get_ads_path

# 日志保存的根目录
LOG_ROOT = get_ads_path("logs")
# 确保日志目录的存在
os.makedirs(LOG_ROOT, exist_ok=True)  # 不存在就创建


def get_logger(name: str = None, log_level: int = logging.DEBUG) -> logging.Logger:
    """
    获取配置好的logger实例

    Args:
        name: logger名称，默认为None时使用root logger
        log_level: 日志级别，默认为DEBUG

    Returns:
        配置好的Logger对象
    """
    logger = logging.getLogger(name)
    logger.setLevel(log_level)

    # 避免重复添加handler
    if logger.handlers:
        return logger

    # 定义日志格式
    formatter = logging.Formatter(
        fmt='%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # 控制台Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # 文件Handler - 按日期生成日志文件
    log_file = os.path.join(LOG_ROOT, f"{datetime.now().strftime('%Y-%m-%d')}.log")
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(log_level)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger

logger=get_logger()