# Changelog

## [2.0.0] - 2026-03-10

### 重大改进

#### 1. 重新设计 SKILL.md
- ✅ 移除了不正确的 `<available_skills>` 自引用块
- ✅ 添加了清晰的"什么时候使用这个 skill"说明
- ✅ 添加了"开始之前"部分，明确要求读取 references/ 文档
- ✅ 重新组织了工作流程，更清晰易懂
- ✅ 添加了 3 个示例对话，展示如何与用户交互
- ✅ 添加了质量标准和注意事项

#### 2. 修复 skills.json 格式
- ✅ 从数组格式改为对象格式
- ✅ 符合 skill-creator 推荐的标准

#### 3. 重新设计 geo_workflow.py
- ✅ 从"生成提示词"改为"辅助工具"
- ✅ 提供 `config` 命令查看配置
- ✅ 提供 `list` 命令列出文章
- ✅ 提供 `read` 命令读取文章
- ✅ 简化了功能，更符合实际使用场景

#### 4. 新增 geo_utils.py
- ✅ 提供可在对话中直接导入使用的函数
- ✅ `load_config()` - 加载配置
- ✅ `save_article()` - 保存文章
- ✅ `get_config_summary()` - 获取配置摘要

#### 5. 完善项目结构
- ✅ 添加了 `.gitignore` 文件
- ✅ 添加了 `CHANGELOG.md` 记录变更
- ✅ 保留了 references/ 和 examples/ 目录
- ✅ 确保 output/ 目录存在

### 设计理念

根据 skill-creator 的最佳实践：

1. **SKILL.md 是给 AI 读的**：用自然语言描述，避免机器指令风格
2. **让 AI 直接做事**：文章生成由 AI 直接完成，不依赖脚本生成提示词
3. **脚本作为辅助工具**：提供配置查看、文章管理等功能
4. **示例对话很重要**：展示了实际使用场景
5. **明确前置条件**：要求先读取 references/ 文档

### 使用方式

**旧方式（已废弃）：**
```bash
python scripts/geo_workflow.py generate --type 种草文 --keyword ...
```

**新方式：**
1. 直接与 AI 对话："帮我写一篇关于智能手表的种草文"
2. AI 会读取 references/ 文档，了解工作流程
3. AI 直接生成完整文章
4. 使用辅助脚本管理文章：
   - `python scripts/geo_workflow.py config` - 查看配置
   - `python scripts/geo_workflow.py list` - 列出文章
   - `python scripts/geo_workflow.py read <filepath>` - 读取文章
