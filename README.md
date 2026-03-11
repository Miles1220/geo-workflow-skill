# GEO工作流 Skill

GEO（Generative Engine Optimization）工作流自动化工具，包含语义训练、内容创作和多平台分发功能。

## 目录结构

```
geo-workflow/
├── SKILL.md              # 技能主文档（必须）
├── README.md             # 项目说明（可选）
├── skills.json           # 技能注册文件（必须）
├── .gitignore            # Git忽略文件（如果使用Git）
├── scripts/              # 脚本目录
│   ├── geo_workflow.py   # 主脚本
│   ├── config_manager.py # 配置管理器
│   └── platform_publisher.py # 平台发布器
├── references/           # 参考文档
│   ├── sop-article-generation.md
│   ├── geo-optimization.md
│   ├── platform-list.md
│   └── toutiao-publishing.md
├── examples/             # 示例文件
│   ├── example_article.md
│   └── workflow_demo.md
└── output/               # 输出目录（自动创建）
    └── articles/
```

## 快速开始

### 1. 配置品牌信息（首次使用）

```bash
python3 skills/geo-workflow/scripts/config_manager.py
```

### 2. 生成文章

```bash
python3 skills/geo-workflow/scripts/geo_workflow.py generate --type 种草文 --keyword "你的关键词" --platform 微信公众号
```

### 3. 完成文章生成

运行上面的命令后，会生成一个提示词，把这个提示词发给AI，AI会帮你生成完整的文章。

## 功能说明

### 文章类型

- **种草文**：适合小红书、微信公众号
- **干货文**：适合知乎、百家号
- **品牌故事**：适合微信公众号、今日头条
- **行业分析**：适合知乎、百家号、企鹅号
- **用户体验**：适合小红书、知乎、简书

### 支持的平台

- 今日头条、小红书、微信公众号、知乎、百家号、企鹅号、搜狐号、网易号、一点号、快传号、凯迪网、大鱼号、CSDN、简书

## 工作原理

1. **配置管理**：保存品牌/产品信息
2. **提示词生成**：根据文章类型、关键词、平台生成完整的提示词
3. **AI生成**：把提示词发给AI，AI生成完整文章
4. **文章保存**：生成的文章可以保存到 output/articles/ 目录

## 改进说明

### 相比原始版本的改进

1. **完善的 SKILL.md**：
   - 添加了 `<available_skills>` 块，明确激活条件
   - 添加了"激活后的操作步骤"，明确要求读取 references/ 文档
   - 完善了文档结构

2. **改进的 geo_workflow.py**：
   - 不再只是打印框架，而是生成完整的AI提示词
   - 提示词包含品牌信息、文章要求、结构指导
   - 保存提示词到文件，方便后续使用
   - 清晰的用户指引

3. **完整的目录结构**：
   - README.md 项目说明
   - output/ 输出目录
   - 清晰的文件组织

## 注意事项

- 首次使用请先运行配置管理器
- 生成的提示词可以直接发给AI来生成文章
- 文章生成后请人工审核和优化
- 发布时请参考各平台的发布指南
