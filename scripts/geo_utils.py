"""
GEO工作流工具模块
提供在对话中直接使用的便捷函数
"""

import os
import sys
import json
import datetime
from pathlib import Path

# 添加脚本目录到路径
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))

# 配置文件路径
CONFIG_PATH = Path.home() / ".openclaw" / "geo-config.json"

# 输出目录
BASE_DIR = SCRIPT_DIR.parent
OUTPUT_DIR = BASE_DIR / "output" / "articles"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_config() -> dict:
    """加载配置文件"""
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_article(title: str, content: str, article_type: str = "通用") -> str:
    """
    保存文章到文件
    
    Args:
        title: 文章标题
        content: 文章内容
        article_type: 文章类型
        
    Returns:
        保存的文件路径
    """
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_title = "".join(c for c in title if c.isalnum() or c in (" ", "-", "_")).rstrip()
    safe_title = safe_title[:50]
    filename = f"{timestamp}_{safe_title}.md"
    filepath = OUTPUT_DIR / filename
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"# {title}\n\n")
        f.write(f"**类型：** {article_type}\n")
        f.write(f"**生成时间：** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("---\n\n")
        f.write(content)
    
    return str(filepath)


def get_config_summary() -> str:
    """获取配置摘要"""
    config = load_config()
    if not config:
        return "未配置品牌信息"
    
    summary = []
    if config.get('企业全称/对外推广品牌名称'):
        summary.append(f"品牌：{config['企业全称/对外推广品牌名称']}")
    if config.get('核心产品/服务名称'):
        summary.append(f"产品：{config['核心产品/服务名称']}")
    if config.get('核心卖点'):
        summary.append(f"卖点：{config['核心卖点']}")
    
    return " | ".join(summary)
