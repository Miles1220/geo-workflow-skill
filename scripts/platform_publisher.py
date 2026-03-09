#!/usr/bin/env python3
"""
GEO工作流 - 多平台分发
支持调用OpenClaw的browser工具进行实际发布
"""

import argparse
import json
import sys
from pathlib import Path

PLATFORMS = {
    "今日头条": {
        "url": "https://mp.toutiao.com/",
        "publish_url": "https://mp.toutiao.com/profile_v4/graphic/publish",
        "draft_url": "https://mp.toutiao.com/profile_v4/manage/draft",
        "content_url": "https://mp.toutiao.com/profile_v4/manage/content/all",
        "title_length": "20-30字",
        "cover_size": "1280x720",
        "tags": "3-5个",
        "publish_time": "早6-8，午11-13，晚17-19",
        "quick_steps": [
            "1. 直接导航到发布页面：https://mp.toutiao.com/profile_v4/graphic/publish",
            "2. 如果有草稿，点击「继续编辑」按钮",
            "3. 输入标题（20-30字）和正文内容",
            "4. 选择封面（可选「无封面」快速发布）",
            "5. 选择广告设置（可选「不投放广告」）",
            "6. 点击「预览并发布」→「确认发布」",
            "7. 发布后查看状态：https://mp.toutiao.com/profile_v4/manage/content/all"
        ]
    },
    "小红书": {
        "url": "https://www.xiaohongshu.com/",
        "title_length": "20字以内",
        "cover_size": "3:4或1:1",
        "tags": "10-15个",
        "publish_time": "早7-9，午12-13，晚18-22"
    },
    "微信公众号": {
        "url": "https://mp.weixin.qq.com/",
        "title_length": "26字以内",
        "cover_size": "2.35:1",
        "tags": "无",
        "publish_time": "晚20-22点"
    },
    "知乎": {
        "url": "https://www.zhihu.com/",
        "title_length": "问题形式或价值陈述",
        "cover_size": "无强制要求",
        "tags": "话题",
        "publish_time": "工作日晚19-21点"
    },
    "百家号": {
        "url": "https://baijiahao.baidu.com/",
        "title_length": "20-30字",
        "cover_size": "1280x720",
        "tags": "3-5个",
        "publish_time": "早7-9，晚18-21"
    },
    "企鹅号": {
        "url": "https://om.qq.com/",
        "title_length": "20-30字",
        "cover_size": "1280x720",
        "tags": "3-5个",
        "publish_time": "早8-10，晚19-21"
    },
    "搜狐号": {
        "url": "https://mp.sohu.com/",
        "title_length": "20-30字",
        "cover_size": "1280x720",
        "tags": "3-5个",
        "publish_time": "早7-9，晚18-20"
    },
    "网易号": {
        "url": "https://mp.163.com/",
        "title_length": "20-30字",
        "cover_size": "1280x720",
        "tags": "3-5个",
        "publish_time": "早7-9，晚18-21"
    },
    "一点号": {
        "url": "https://mp.yidianzixun.com/",
        "title_length": "20-30字",
        "cover_size": "1280x720",
        "tags": "3-5个",
        "publish_time": "早7-9，晚18-21"
    },
    "快传号": {
        "url": "https://kuaichuan.360kuai.com/",
        "title_length": "20-30字",
        "cover_size": "1280x720",
        "tags": "3-5个",
        "publish_time": "早7-9，晚18-21"
    },
    "凯迪网": {
        "url": "https://9kd.com/",
        "title_length": "20-30字",
        "cover_size": "无强制要求",
        "tags": "3-5个",
        "publish_time": "早7-9，晚18-21"
    },
    "大鱼号": {
        "url": "https://mp.dayu.com/",
        "title_length": "20-30字",
        "cover_size": "1280x720",
        "tags": "3-5个",
        "publish_time": "早7-9，晚18-21"
    },
    "CSDN": {
        "url": "https://blog.csdn.net/",
        "title_length": "清晰明确",
        "cover_size": "无强制要求",
        "tags": "3-5个技术标签",
        "publish_time": "工作日早9-11，晚19-21"
    },
    "简书": {
        "url": "https://www.jianshu.com/",
        "title_length": "清晰明确",
        "cover_size": "无强制要求",
        "tags": "3-5个专题",
        "publish_time": "早8-10，晚19-22"
    }
}


def print_publish_checklist():
    """打印发布前检查清单"""
    print("\n📋 发布前检查清单：")
    print("   [ ] 内容原创性检查")
    print("   [ ] 文字校对（无错别字）")
    print("   [ ] 合规性检查（无虚假宣传，符合广告法）")
    print("   [ ] 标题符合平台要求")
    print("   [ ] 封面图准备好")
    print("   [ ] 标签/话题选择完成")


def print_platform_guide(platform_name):
    """打印指定平台的发布指南"""
    if platform_name not in PLATFORMS:
        print(f"❌ 不支持的平台：{platform_name}")
        print("支持的平台：")
        for p in PLATFORMS.keys():
            print(f"  - {p}")
        return False
    info = PLATFORMS[platform_name]
    print(f"\n📰 === 发布到 {platform_name} ===")
    print("=" * 60)
    print(f"平台地址：{info['url']}")
    if "publish_url" in info:
        print(f"发布页面：{info['publish_url']}")
    if "draft_url" in info:
        print(f"草稿箱：{info['draft_url']}")
    if "content_url" in info:
        print(f"作品管理：{info['content_url']}")
    print(f"标题要求：{info['title_length']}")
    print(f"封面尺寸：{info['cover_size']}")
    print(f"标签要求：{info['tags']}")
    print(f"推荐发布时间：{info['publish_time']}")
    if "quick_steps" in info:
        print("\n⚡ 快捷操作步骤（减少截图识别）：")
        for step in info["quick_steps"]:
            print(f"   {step}")
    return True


def load_article_content(file_path):
    """从文件加载文章内容"""
    path = Path(file_path)
    if not path.exists():
        print(f"❌ 文件不存在：{file_path}")
        return None
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main():
    parser = argparse.ArgumentParser(description='GEO工作流 - 多平台分发')
    parser.add_argument('platform', help=f'发布平台（支持：{"/".join(PLATFORMS.keys())}）')
    parser.add_argument('title', help='文章标题')
    parser.add_argument('content_file', nargs='?', help='文章内容文件路径（.md）')
    parser.add_argument('--browser', action='store_true', help='使用OpenClaw browser工具打开平台并生成快照')
    
    args = parser.parse_args()
    
    if not print_platform_guide(args.platform):
        sys.exit(1)
    
    print_publish_checklist()
    
    content = None
    if args.content_file:
        content = load_article_content(args.content_file)
        if content:
            print(f"\n✅ 已加载文章内容，共 {len(content)} 字符")
    
    print("\n" + "=" * 60)
    print("✅ 发布指南已提供！")
    
    if args.browser:
        print(f"\n🌐 正在通过OpenClaw browser工具打开 {args.platform}...")
        print("请使用以下browser工具命令：")
        print(f"  browser action=open url={PLATFORMS[args.platform]['url']}")
        print(f"  browser action=snapshot")
        print("  然后按照发布指南进行操作！")


if __name__ == "__main__":
    main()
