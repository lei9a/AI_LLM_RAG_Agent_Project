""""
为整个工程提供绝对路径
"""
import os


def get_project_root() -> str:
    """"
    获取工程所在的根目录
    :return:字符串根目录
    """
    current_file = os.path.abspath(__file__)
    current_dir = os.path.dirname(current_file)
    project_root = os.path.dirname(current_dir)
    return project_root

def get_ads_path(relative_path: str)-> str:
    """
    传递相对路劲得到绝对路径
    :param relative_path: 相对路径
    :return: 绝对路径
    """
    project_root = get_project_root()
    #项目的绝对路径加相对路径就是该py的绝对路径
    return os.path.join(project_root, relative_path)
