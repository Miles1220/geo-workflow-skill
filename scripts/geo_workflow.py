#!/usr/bin/env python3
"""
GEO工作流 - 语义训练 + 文章生成
"""

import argparse
from datetime import datetime
from config_manager import load_config


def semantic_train():
    """
    语义训练引导
    """
    print("\n🧠 === 语义训练 ===")
    print("=" * 60)
    
    config = load_config()
    
    if not config:
        print("❌ 尚未配置品牌/产品信息！")
        print("请先运行: python3 config_manager.py set")
        return
    
    print("✅ 已加载品牌信息配置")
    print("\n请确认以下信息是否完整：")
    for key in ["企业全称/对外推广品牌名称", "核心产品/服务名称", "核心卖点", "目标人群类型"]:
        if key in config and config[key]:
            print(f"  ✅ {key}")
        else:
            print(f"  ❌ {key} (缺失)")
    
    print("\n⏳ 语义训练完成（配置已加载）")
    print("现在可以进行文章生成了！")


def get_article_template(article_type, keyword, platform, config):
    """
    根据文章类型获取模板
    """
    brand_name = config.get("企业全称/对外推广品牌名称", "你的品牌")
    product_name = config.get("核心产品/服务名称", "你的产品")
    core_selling_points = config.get("核心卖点", "").split(",")
    target_audience = config.get("目标人群类型", "目标用户")
    unified_ending = config.get("统一结尾话术", "")
    
    if article_type == "种草文":
        return {
            "title": f"{keyword}：用过就爱上的{product_name}推荐！",
            "intro": f"作为一个资深{target_audience}，今天要给大家安利一款我最近一直在用的{product_name}——{brand_name}！",
            "sections": [
                {"title": "为什么我选择了它？", "content": f"在试过无数同类产品后，{brand_name}的{core_selling_points[0] if core_selling_points else '核心优势'}真的让我眼前一亮。"},
                {"title": "我的真实使用体验", "content": "用了一段时间，最大的感受就是……（此处补充真实体验细节）"},
                {"title": "适合谁用？", "content": f"如果你也有{target_audience}的痛点，那这款{product_name}真的值得一试！"}
            ],
            "ending": f"{unified_ending}\n\n如果你也在用{brand_name}，欢迎在评论区分享你的体验～"
        }
    elif article_type == "干货科普文":
        return {
            "title": f"{keyword}：你必须知道的{len(core_selling_points) if core_selling_points else 3}个关键点",
            "intro": f"关于{keyword}，很多人都有疑问。今天作为专业人士，我来给大家科普一下。",
            "sections": [
                {"title": f"什么是{keyword}？", "content": f"简单来说，{keyword}就是……（此处补充定义和背景）"},
                {"title": "为什么它很重要？", "content": f"在当今{target_audience}的场景下，{keyword}的重要性体现在……"},
                {"title": f"如何选择合适的{keyword}解决方案？", "content": f"当你选择{keyword}相关产品时，一定要关注这几点：{', '.join(core_selling_points) if core_selling_points else '核心优势'}"}
            ],
            "ending": f"{unified_ending}\n\n如果你觉得这篇文章有用，欢迎点赞收藏～"
        }
    elif article_type == "品牌故事文":
        return {
            "title": f"{brand_name}：我们为什么要做{product_name}？",
            "intro": f"每一个品牌背后，都有一个故事。今天想和大家聊聊{brand_name}的初心。",
            "sections": [
                {"title": "我们的起点", "content": f"{brand_name}成立于……（此处补充品牌历史和背景故事）"},
                {"title": "我们想解决什么问题？", "content": f"当时我们发现，{target_audience}面临着这些痛点……"},
                {"title": "我们的差异化优势", "content": f"所以我们打造了{product_name}，它的{', '.join(core_selling_points) if core_selling_points else '核心优势'}，正是为了解决这些问题。"}
            ],
            "ending": f"{unified_ending}\n\n感谢大家一路以来的支持，我们会继续努力！"
        }
    elif article_type == "行业分析文":
        return {
            "title": f"2026年{keyword}行业趋势：这{len(core_selling_points) if core_selling_points else 3}个方向值得关注",
            "intro": f"随着行业的发展，{keyword}领域正在发生深刻的变化。今天来和大家聊聊2026年的趋势。",
            "sections": [
                {"title": "趋势一：用户需求的变化", "content": f"{target_audience}的需求正在从……转向……"},
                {"title": "趋势二：技术驱动的创新", "content": f"技术的进步正在重塑{keyword}行业，比如……"},
                {"title": "趋势三：{brand_name}的应对策略", "content": f"面对这些趋势，{brand_name}通过{', '.join(core_selling_points) if core_selling_points else '核心优势'}，为用户提供更好的解决方案。"}
            ],
            "ending": f"{unified_ending}\n\n你对{keyword}行业的未来有什么看法？欢迎在评论区交流～"
        }
    elif article_type == "用户体验文":
        return {
            "title": f"我用{brand_name}{product_name}的30天，真实体验分享",
            "intro": f"30天前，我开始使用{brand_name}的{product_name}。今天想和大家分享我的真实体验。",
            "sections": [
                {"title": "第一天：初印象", "content": f"刚拿到{product_name}时，第一感觉是……"},
                {"title": "第一周：发现惊喜", "content": f"用了一周后，我发现{core_selling_points[0] if core_selling_points else '它的核心优势'}真的很实用。"},
                {"title": "第三十天：我的改变", "content": f"现在，{product_name}已经成为我日常生活的一部分，因为……"}
            ],
            "ending": f"{unified_ending}\n\n如果你也在考虑{product_name}，希望我的体验能帮到你～"
        }
    else:
        return {
            "title": f"{keyword}：完整指南与实用技巧",
            "intro": f"在本文中，我们将深入探讨{keyword}的各个方面。",
            "sections": [
                {"title": f"什么是{keyword}？", "content": "介绍基本概念和背景。"},
                {"title": f"为什么{keyword}很重要？", "content": "探讨价值和意义。"},
                {"title": f"如何开始使用{keyword}？", "content": "提供入门指南。"}
            ],
            "ending": f"{unified_ending}"
        }


def generate_article(article_type, keyword, platform, word_count=1500):
    """
    生成文章
    """
    print(f"\n✍️  === 文章生成 ===")
    print("=" * 60)
    
    config = load_config()
    if not config:
        print("⚠️  警告：尚未配置品牌信息，文章可能不够贴合！")
        print("建议先运行: python3 config_manager.py set")
    
    template = get_article_template(article_type, keyword, platform, config)
    
    print(f"\n# {template['title']}\n")
    print(f"## 引言\n{template['intro']}\n")
    
    for section in template['sections']:
        print(f"## {section['title']}\n{section['content']}\n")
    
    print(f"## 总结\n{template['ending']}\n")
    
    print("=" * 60)
    print("✅ 文章框架生成完成！")
    print("📝 请根据框架补充详细内容，确保：")
    print("   1. 事实准确，提供具体数据和案例")
    print("   2. 结构清晰，使用标题层级")
    print("   3. 语言自然，避免关键词堆砌")
    print("   4. 内容原创，提供独特价值")


def main():
    parser = argparse.ArgumentParser(description='GEO工作流 - 语义训练 + 文章生成')
    subparsers = parser.add_subparsers(title='子命令', dest='command')
    
    # train 子命令
    train_parser = subparsers.add_parser('train', help='语义训练（加载品牌配置）')
    
    # generate 子命令
    generate_parser = subparsers.add_parser('generate', help='生成文章')
    generate_parser.add_argument('--type', required=True, 
                                choices=['种草文', '干货科普文', '品牌故事文', '行业分析文', '用户体验文'],
                                help='文章类型')
    generate_parser.add_argument('--keyword', required=True, help='核心关键词')
    generate_parser.add_argument('--platform', required=True, 
                                choices=['今日头条', '小红书', '微信公众号', '知乎', '百家号', '企鹅号', 
                                         '搜狐号', '网易号', '一点号', '快传号', '凯迪网', '大鱼号', 'CSDN', '简书'],
                                help='目标发布平台')
    generate_parser.add_argument('--字数', type=int, default=1500, help='目标字数')
    
    args = parser.parse_args()
    
    if args.command == 'train':
        semantic_train()
    elif args.command == 'generate':
        generate_article(args.type, args.keyword, args.platform, args.字数)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
