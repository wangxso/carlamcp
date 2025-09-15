import loguru
import sys
import os
from pathlib import Path

# 确保日志目录存在
log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)

# 移除默认的handler
loguru.logger.remove()

# 控制台输出 - 只显示INFO及以上级别
loguru.logger.add(
    sys.stderr, 
    format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{extra[name]: <15}</cyan> | {message}", 
    level="INFO",
    colorize=True
)

# 文件输出 - 记录所有级别
loguru.logger.add(
    log_dir / "carla_mcp.log",
    format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: <8} | {extra[name]: <15} | {message}",
    rotation="50 MB",
    retention="7 days",
    compression="zip",
    level="DEBUG",
    enqueue=True,  # 异步写入
    backtrace=True,  # 包含完整的traceback
    diagnose=True   # 包含变量值
)

# 错误日志单独文件
loguru.logger.add(
    log_dir / "carla_mcp_errors.log",
    format="{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: <8} | {extra[name]: <15} | {message}",
    rotation="10 MB",
    retention="30 days",
    level="ERROR",
    enqueue=True,
    backtrace=True,
    diagnose=True
)

def get_logger(name: str):
    """Get a logger with the specified name."""
    logger = loguru.logger.bind(name=name)
    
    # 首次使用时记录一条初始化信息
    logger.debug(f"Logger initialized for module: {name}")
    
    return logger

# 启动时的测试
def test_logger():
    """测试日志功能"""
    test_logger = get_logger("startup")
    test_logger.info("=== CARLA MCP Logger Initialized ===")
    test_logger.debug("Debug level logging enabled")
    test_logger.info(f"Log files location: {log_dir.absolute()}")
    return True

# 自动测试
if __name__ == "__main__":
    test_logger()
else:
    # 在导入时自动测试一次
    test_logger()