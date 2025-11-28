

# 🎓 企业级本地知识库问答助手 (DeepSeek-RAG)

> 基于 **DeepSeek V3** 大模型 + **ChromaDB** 向量数据库构建的垂直领域智能问答系统。

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-ff4b4b)](https://streamlit.io/)
[![DeepSeek](https://img.shields.io/badge/AI-DeepSeek%20V3-blueviolet)](https://www.deepseek.com/)

---

## 🖼️ 项目演示

![img.png](img.png)
*(注：请在本地运行后截图，保存为 demo.png 并上传到仓库根目录，以替换此占位符)*

## 📖 项目简介

这是一个**全栈 AI 应用 (Full-Stack AI Application)**，旨在解决通用大模型在垂直领域（如教育、医疗、企业内部文档）存在“幻觉”和“知识缺失”的问题。

本项目实现了一套完整的 **RAG (检索增强生成)** 流程：从非结构化数据 (Markdown) 的清洗与入库，到本地向量检索，最后结合 DeepSeek 大模型进行精准问答。特别针对 **理科教育场景** 进行了优化，完美支持 **LaTeX 公式渲染** 和 **本地/网络图片** 的混合排版显示。

## ✨ 核心功能亮点

- **🧠 私有知识库构建**：
  - 支持批量导入 Markdown 格式的题库/文档。
  - 使用 **Sentence-Transformers** (多语言版) 进行本地 Embedding，保障数据隐私。
  - 实现了基于 **ChromaDB** 的高效向量检索与持久化存储。

- **🤖 智能问答引擎**：
  - 接入 **DeepSeek V3** API，提供低成本、高智商的推理能力。
  - 支持 **流式输出 (Streaming)**，模拟打字机效果，提升用户体验。
  - 内置专业的 **Prompt Engineering (提示工程)**，强制 AI 扮演金牌辅导老师角色。

- **🎨 极致的前端体验**：
  - 基于 **Streamlit** 开发的现代化 Web 界面，采用自定义 CSS 美化。
  - **多模态渲染引擎**：解决了 RAG 系统中常见的本地图片路径失效问题，支持 Base64 转码显示。
  - **公式完美显示**：自动识别并渲染 LaTeX 数学公式（如 $E=mc^2$）。

## 🛠️ 技术栈

| 模块 | 技术选型 | 说明 |
| :--- | :--- | :--- |
| **前端 UI** | Streamlit | 快速构建交互式 Web 应用，集成自定义 CSS |
| **后端逻辑** | Python 3.10 | 核心开发语言 |
| **大模型** | DeepSeek V3 | 通过 OpenAI SDK 调用，高性价比 |
| **向量数据库** | ChromaDB | 轻量级本地向量库，无需部署复杂服务 |
| **Embedding** | Sentence-Transformers | 使用 `paraphrase-multilingual-MiniLM-L12-v2` |
| **数据处理** | Pandas / Regex | 数据清洗、图片路径正则替换 |

## 🚀 快速开始 (Quick Start)

### 1. 克隆项目
```bash
git clone https://github.com/你的用户名/你的仓库名.git
cd 你的仓库名

  

2. 环境准备

推荐使用 Conda 创建虚拟环境：
code Bash

    
conda create -n ai_tutor python=3.10
conda activate ai_tutor
pip install -r requirements.txt

  

3. 下载模型 & 构建知识库

本项目会自动从国内镜像下载 Embedding 模型，并扫描 data/ 目录下的文档建立索引。
code Bash

    
# 第一步：下载模型 (自动过滤大文件)
python download_model.py

# 第二步：构建/更新向量数据库
python 1_build_db.py

  

4. 启动应用

请先在 app.py 中填入你的 DeepSeek API Key，然后运行：
code Bash

    
streamlit run app.py

  

浏览器将自动打开 http://localhost:8501。
📂 项目结构
code Text

    
├── data/                  # [数据源] 存放 Markdown 题目文件和图片
├── my_model_cn/           # [模型] 本地 Embedding 模型 (自动下载)
├── my_vector_db/          # [数据库] ChromaDB 向量存储文件
├── download_model.py      # [脚本] 模型下载器 (含国内镜像配置)
├── 1_build_db.py          # [脚本] ETL 与 建库脚本
├── app.py                 # [主程序] Streamlit Web 应用
├── requirements.txt       # [依赖] 项目依赖包列表
└── README.md              # [文档] 项目说明书

  

⚠️ 注意事项

    API Key 安全：请勿将包含真实 API Key 的代码上传到公共仓库。

    图片显示：如果 Markdown 引用了本地图片，请确保图片也存在于 data/ 目录下，程序会自动进行 Base64 转码处理。

🤝 贡献与联系

欢迎提交 Issue 或 Pull Request。
作者：[li]
Email: [3330790990@qq.com]


    



