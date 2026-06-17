import logging
import sys
from pathlib import Path



def setup_logger(name: str = "SalesEngine") -> logging.Logger:
    # 找到logs文件存放目录
    root_directory_path = Path(__file__).resolve().parent.parent
    log_path = root_directory_path/"logs"
    log_path.mkdir(parents=True, exist_ok=True)
    
    # 拼接出最终的日志文件路径
    log_file = log_path / "system.log"
    
    logger = logging.getLogger(name)
    
    # 每次重新配置前，先清空历史 Handler，完美适配 Spyder/Jupyter 调试环境
    if logger.hasHandlers():
        logger.handlers.clear()

    # 设置全局最低日志拦截级别
    logger.setLevel(logging.INFO) 

    # 1. 定义工业级日志格式
    formatter = logging.Formatter(
        fmt='%(asctime)s | %(levelname)-8s | %(filename)s:%(lineno)d | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # 2. 配置屏幕输出处理器 (Console)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    
    # 将处理器挂载到 logger 上
    logger.addHandler(console_handler)
    
    # 直接实例化，它如果发现文件不存在会自动帮你创建一个空的 system.log
    file_handler = logging.FileHandler(filename=log_file, mode="a", encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger

# 暴露出一个默认的 logger 实例供其他文件直接导入
logger = setup_logger()