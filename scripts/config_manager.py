#!/usr/bin/env python3
"""
GEO工作流 - 配置管理
管理品牌/产品信息配置
"""

import argparse
import json
import os
from pathlib import Path

CONFIG_PATH = Path.home() / ".openclaw" / "geo-config.json"


def load_config():
    """加载配置文件"""
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_config(config):
    """保存配置文件"""
    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_PATH, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=2)
    print(f"✅ 配置已保存到 {CONFIG_PATH}")


def print_config(config):
    """打印当前配置"""
    if not config:
        print("❌ 暂无配置，请先运行 'config set' 来设置品牌信息")
        return
    print("\n📋 当前品牌信息配置：")
    print("=" * 60)
    for key, value in config.items():
        print(f"{key}: {value}")
    print("=" * 60)


def set_config():
    """交互式设置配置"""
    print("\n🔧 品牌信息配置向导")
    print("=" * 60)
    config = {}
    
    config["企业全称/对外推广品牌名称"] = input("企业全称/对外推广品牌名称: ")
    config["成立时间/注册资本/股东背景"] = input("成立时间/注册资本/股东背景: ")
    config["公司定位"] = input("公司定位: ")
    config["核心业务范围"] = input("核心业务范围 (用逗号分隔): ")
    config["行业地位"] = input("行业地位: ")
    config["官方网站/官微/APP/投教平台"] = input("官方网站/官微/APP/投教平台: ")
    config["联系方式"] = input("联系方式 (电话、邮箱、办公地址): ")
    config["品牌Logo路径"] = input("品牌Logo路径 (可选，直接回车跳过): ")
    config["标准品牌介绍文案 (100字)"] = input("标准品牌介绍文案 (100字): ")
    config["标准品牌介绍文案 (300字)"] = input("标准品牌介绍文案 (300字): ")
    config["标准品牌介绍文案 (500字)"] = input("标准品牌介绍文案 (500字): ")
    
    print("\n📦 产品/服务信息:")
    config["核心产品/服务名称"] = input("核心产品/服务名称: ")
    config["服务对象"] = input("服务对象: ")
    config["核心卖点"] = input("核心卖点 (用逗号分隔): ")
    config["差异化优势"] = input("与同行的差异化优势: ")
    config["定价与政策"] = input("定价与政策 (如可公开，可选，直接回车跳过): ")
    
    print("\n📝 内容素材与案例:")
    config["已有内容素材路径"] = input("已有内容素材路径 (可选，直接回车跳过): ")
    
    print("\n🏆 资质与合规信息:")
    config["资质与合规信息"] = input("资质与合规信息: ")
    config["标准风险提示语"] = input("标准风险提示语: ")
    
    print("\n🎯 目标人群画像:")
    config["目标人群类型"] = input("目标人群类型: ")
    config["投资经验层级"] = input("投资经验层级: ")
    config["关注点"] = input("关注点 (用逗号分隔): ")
    
    print("\n✍️  发文实操补充信息:")
    config["品牌关键词"] = input("品牌关键词 (3-5个，用逗号分隔): ")
    config["内容禁用词/慎用词"] = input("内容禁用词/慎用词 (用逗号分隔，可选，直接回车跳过): ")
    config["统一结尾话术"] = input("统一结尾话术: ")
    config["投教vs营销内容比例"] = input("投教vs营销内容比例 (如 7:3): ")
    config["是否支持署名分析师"] = input("是否支持署名分析师 (是/否): ")
    config["补充发布渠道"] = input("补充发布渠道 (可选，直接回车跳过): ")
    
    save_config(config)
    print_config(config)


def main():
    parser = argparse.ArgumentParser(description='GEO工作流 - 配置管理')
    subparsers = parser.add_subparsers(title='子命令', dest='command')
    
    # show 子命令
    show_parser = subparsers.add_parser('show', help='显示当前配置')
    
    # set 子命令
    set_parser = subparsers.add_parser('set', help='设置/更新配置')
    
    args = parser.parse_args()
    
    if args.command == 'show':
        config = load_config()
        print_config(config)
    elif args.command == 'set':
        set_config()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
