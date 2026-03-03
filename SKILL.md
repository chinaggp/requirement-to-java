---
name: requirement-to-java
description: 专门用于解析需求文档（.doc, .docx, .xlsx）并将其转换为符合企业级规范的 Java 代码。当用户需要分析业务需求、设计数据库表结构、编写 Controller/Service/Mapper 逻辑或从需求说明书开始进行增删改查（CRUD）开发时，请使用此技能。它集成了文档解析、业务建模、架构设计与代码生成的一站式流程。
---

# 需求转 Java 代码 (Requirement to Java)

此技能旨在打通“需求理解”到“代码实现”的最后一公里，确保生成的代码完全符合业务场景和技术规范。

## 🛠️ 核心工作流

### 1. 需求提取与转换 (Extraction & Conversion)
根据文件格式，优先使用 `MarkItDown` 将文档转换为 Markdown，以获得更好的结构化文本：
- **.docx / .pdf / .xlsx**: 
  - 核心步骤：使用 `markitdown [input] > [output].md` 转换。
  - 辅助逻辑：调用 `scripts/markitdown_convert.py` 处理。该系统已整合 `[docx, excel, pdf]` 依赖，可自动处理表格重构、文本提取。
- **.doc**: 优先使用环境中的 `soffice` 转换为 `.docx` 再由 `markitdown` 处理。

### 2. 结构化分析 (Structured Analysis)
在编写代码前，必须先将非结构化文本映射为以下模型：
- **Domain Entities**: 识别实体属性、类型、关联关系（1:1, 1:N）。
- **API Spec**: 定义 Restful 接口、请求参数 (DTO)、返回对象 (VO)。
- **Business Logic**: 梳理业务流转节点、前置条件、状态变更逻辑。

### 3. 代码生成规范 (Coding Standards)
生成的 Java 代码必须严格遵守以下原则（参考 `java_code_review` 技能）：
- **架构**: 经典的 Controller-Service-Mapper 三层架构。
- **持久层**: 优先使用 MyBatis Plus，利用其 BaseMapper 和通用 Service。
- **规范**: 
  - 使用 `@Data` (Lombok) 简化代码。
  - 统一返回格式 `Result<T>`。
  - 完善的 Javadoc 备注。
  - 日志记录与异常捕获。

## 📂 技能资源说明

### 脚本 (Scripts)
- `scripts/markitdown_convert.py`: 使用 MarkItDown 将 Docx 转换为结构化 Markdown。
- `scripts/extract_all.py`: 高可靠性的 Docx 内容提取器。
- `scripts/analyze_logic.py`: 用于提取复杂业务公式的辅助脚本。

### 参考资料 (References)
- `references/project_template.md`: 项目特定的 Base 类和包结构定义。

## 💡 使用提示
- 如果需求文档过于庞大，建议先要求我生成“技术点清单”或“数据库设计建议”，审核通过后再批量生成代码。
- 对于复杂的 Excel 定义（如：字段公式），请明确告知 Sheet 名称或具体行号。
