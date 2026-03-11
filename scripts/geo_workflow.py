#!/usr/bin/env python3
"""
GEO工作流辅助脚本
提供配置管理、文章保存等辅助功能
"""

import os
import sys
import json
import argparse
import datetime
from pathlib import Path
from typing import Dict, Any, Optional

# 配置文件路径
CONFIG_PATH = Path.home() / ".openclaw" / "geo-config.json"

# 输出目录
BASE_DIR = Path(__file__).parent.parent
OUTPUT_DIR = BASE_DIR / "output" / "articles"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_config() -> Dict[str, Any]:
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
    safe_title = safe_title[:50]  # 限制长度
    filename = f"{timestamp}_{safe_title}.md"
    filepath = OUTPUT_DIR / filename
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"# {title}\n\n")
        f.write(f"**类型：** {article_type}\n")
        f.write(f"**生成时间：** {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("---\n\n")
        f.write(content)
    
    return str(filepath)


def list_articles(limit: int = 10) -> list:
    """
    列出最近生成的文章
    
    Args:
        limit: 显示数量
        
    Returns:
        文章文件列表
    """
    articles = sorted(OUTPUT_DIR.glob("*.md"), key=lambda x: x.stat().st_mtime, reverse=True)
    return articles[:limit]


def show_config():
    """显示当前配置"""
    config = load_config()
    if not config:
        print("⚠️  未找到配置文件")
        print("请运行配置管理器：python scripts/config_manager.py")
        return
    
    print("\n" + "="*60)
    print("📋 当前品牌配置")
    print("="*60)
    for key, value in config.items():
        print(f"\n{key}:")
        print(f"  {value}")
    print("\n" + "="*60)


def show_article_list(limit: int = 10):
    """显示文章列表"""
    articles = list_articles(limit)
    
    if not articles:
        print("📭 暂无文章")
        return
    
    print("\n" + "="*60)
    print(f"📚 最近生成的文章（共 {len(articles)} 篇）")
    print("="*60)
    
    for i, article in enumerate(articles, 1):
        mtime = datetime.datetime.fromtimestamp(article.stat().st_mtime)
        print(f"\n{i}. {article.name}")
        print(f"   生成时间：{mtime.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"   路径：{article}")
    
    print("\n" + "="*60)


def read_article(filepath: str):
    """读取文章内容"""
    path = Path(filepath)
    if not path.exists():
        print(f"❌ 文件不存在：{filepath}")
        return
    
    if not path.is_absolute():
        path = OUTPUT_DIR / filepath
    
    print(f"\n📖 {path.name}")
    print("="*60 + "\n")
    print(path.read_text(encoding="utf-8"))
    print("\n" + "="*60)


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='GEO工作流辅助工具')
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # 配置命令
    config_parser = subparsers.add_parser('config', help='查看当前配置')
    
    # 文章列表命令
    list_parser = subparsers.add_parser('list', help='列出最近生成的文章')
    list_parser.add_argument('--limit', type=int, default=10, help='显示数量')
    
    # 读取文章命令
    read_parser = subparsers.add_parser('read', help='读取文章内容')
    read_parser.add_argument('filepath', help='文章文件路径')
    
    args = parser.parse_args()
    
    if args.command == 'config':
        show_config()
    elif args.command == 'list':
        show_article_list(args.limit)
    elif args.command == 'read':
        read_article(args.filepath)
    else:
        parser.print_help()
        print("\n" + "="*60)
        print("💡 使用说明：")
        print("  - 文章生成：直接与AI对话，描述你的需求")
        print("  - 配置品牌：python scripts/config_manager.py")
        print("  - 查看配置：python scripts/geo_workflow.py config")
        print("  - 文章列表：python scripts/geo_workflow.py list")
        print("="*60)


if __name__ == '__main__':
    main()
