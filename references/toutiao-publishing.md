# 头条号发布指南

本文档提供头条号文章发布的完整流程和规范要求。

## 发布前检查清单

- [ ] 内容原创性检查
- [ ] 文字校对（无错别字）
- [ ] 标题优化（20-30字）
- [ ] 封面图准备（1280x720）
- [ ] 标签选择（3-5个）
- [ ] 分类确认

## 详细发布流程

### 步骤1：登录头条号后台

访问 [mp.toutiao.com](https://mp.toutiao.com)，检查是否登陆，如果登陆了则无需提醒用户使用手机号或微信扫码登录。

### 步骤2：进入创作界面

点击左侧菜单「创作」→「写文章」，进入文章编辑页面。

### 步骤3：填写文章内容

**标题：**
- 字数控制在20-30字
- 包含核心关键词
- 吸引点击但避免夸大

**正文：**
- 使用编辑器排版
- 适当使用图片（每300-500字一张）
- 保持段落简短（3-5行一段）
- 使用小标题分隔内容

### 步骤4：设置封面

- 尺寸建议：1280x720
- 格式：JPG、PNG
- 大小：不超过5MB
- 要求：高清、无水印、与内容相关

### 步骤5：选择分类和标签

**分类：**
选择与文章主题最匹配的分类（如：科技、财经、生活等）

**标签：**
- 数量：3-5个
- 选择：与内容强相关的热门标签
- 作用：增加曝光机会

### 步骤6：预览和发布

1. 点击「预览」检查排版效果
2. 确认无误后点击「发布」
3. 等待审核通过（通常1-2小时）

## 内容规范

### 禁止内容

- 虚假信息
- 低俗内容
- 侵权内容
- 营销广告（硬广）
- 敏感话题

### 推荐内容

- 实用干货
- 独家观点
- 深度分析
- 真实案例
- 积极向上

## 封面图规范

### 技术要求

- 尺寸：1280x720（16:9）
- 格式：JPG或PNG
- 文件大小：不超过5MB
- 分辨率：建议72dpi以上

### 设计要求

- 主视觉突出
- 文字不超过10个
- 色彩协调
- 品牌一致性（可选）
- 无水印、无二维码

### 注意事项

- 避免使用模糊图片
- 避免过度使用滤镜
- 避免拼接痕迹明显
- 确保图片版权合规

## 文档导入流程

如果你有现成的 .docx 文档，可以使用文档导入功能快速将内容导入到编辑器中。

### ⚠️ 关键注意事项

**绝对不要搞混两个按钮！**

- ❌ 不要点击页面上的「选择文档」按钮
- ✅ 要点击我们暴露出来的文件输入框（即「选择文件」按钮）

### 详细操作步骤

#### 步骤 1：打开文档导入对话框

在文章编辑页面，点击上方工具栏中**最右边的按钮**（文档导入按钮），打开文档导入对话框。

可以使用 JavaScript 点击：

```javascript
const toolbar = document.querySelector('[class*="toolbar"], [class*="ToolBar"]');
if (toolbar) {
  const buttons = Array.from(toolbar.querySelectorAll('button'));
  if (buttons.length > 0) {
    const lastButton = buttons[buttons.length - 1];
    lastButton.click();
  }
}
```

点击后等待 1 秒，让对话框完全打开。

#### 步骤 2：暴露并显示文件输入框

在文档导入对话框中，找到并暴露文件输入框，使其可见且可点击：

```javascript
const dialog = document.querySelector('[role="dialog"]') || 
               document.querySelector('[class*="dialog"]') || 
               document.querySelector('[class*="Dialog"]');

if (dialog) {
  const fileInput = dialog.querySelector('input[type="file"]');
  if (fileInput) {
    fileInput.style.display = 'block';
    fileInput.style.position = 'relative';
    fileInput.style.zIndex = '9999';
    fileInput.style.width = '300px';
    fileInput.style.height = '50px';
    fileInput.style.opacity = '1';
    fileInput.style.top = '0';
    fileInput.style.left = '0';
  }
}
```

#### 步骤 3：使用浏览器 upload 功能上传文件

使用浏览器的 upload 功能上传目标 .docx 文件：

```
browser upload: paths = ["/path/to/your/document.docx"]
```

#### 步骤 4：点击暴露出来的文件输入框

⚠️ **关键步骤：点击我们暴露出来的文件输入框，不是页面上的「选择文档」按钮！**

```javascript
const dialog = document.querySelector('[role="dialog"]') || 
               document.querySelector('[class*="dialog"]') || 
               document.querySelector('[class*="Dialog"]');

if (dialog) {
  const fileInput = dialog.querySelector('input[type="file"]');
  if (fileInput) {
    fileInput.click(); // 点击我们暴露出来的文件输入框
  }
}
```

#### 步骤 5：等待文档导入完成

等待 8-10 秒，让系统完成文档导入：

```
wait: 10000ms
```

#### 步骤 6：验证导入结果

获取页面快照，确认：
- 文档对话框已关闭
- 编辑器标题已自动填充
- 编辑器字数统计显示正确的字数
- 完整的文章内容已出现在编辑器中

### 支持的文件格式

- .docx（推荐）
- .pdf
- .txt

最大文件大小：15MB

注意：.doc 格式暂不支持。

### 记忆口诀

**「暴露 → 上传 → 点击暴露的」**

1. 先**暴露**文件输入框
2. 再**上传**文件
3. 最后**点击暴露的**文件输入框（不是页面上的「选择文档」按钮！）

## 常见问题

**Q：审核需要多长时间？**
A：通常1-2小时，高峰时段可能延长。

**Q：文章被拒绝怎么办？**
A：查看拒绝原因，修改后重新提交。

**Q：如何提高推荐量？**
A：优化标题和封面，提高内容质量，选择合适的标签。
