PLAN.md (v0.2 修订稿)
项目代号： "Genesis Engine"
核心目标 (Core Goal):
创建一个极简的Web应用，支持中/英双语界面，允许用户输入“困境”和“灵感”，然后根据用户所在地区，调用最合适的AI模型，生成并展示一个短篇故事。

技术选型 (Tech Stack):
后端: Python (使用 Flask 框架)。

前端: 原生 HTML, CSS, 和 JavaScript。

AI模型:

主模型 (国际): Google Gemini 2.5 Flash (通过API调用)。

备用/中国区模型: 接入一个性能强劲的国产大模型API，例如 文心一言 (ERNIE Bot)、通义千问 (Tongyi Qianwen) 或 Kimi Chat (Moonshot AI)。

依赖库与工具 (根据你的建议更新):

python-dotenv: 用于管理环境变量 (如API密钥)，避免硬编码。

flask-cors: 用于处理跨域请求（如果未来前后端分离部署）。

gunicorn / waitress: 用于生产环境部署。

pytest + requests: 用于端到端测试。

架构设计 (Architecture Design):
AI模型抽象层 (Abstraction Layer): 这是解决多模型问题的核心。我们的主程序 app.py 不直接调用任何特定的AI API。相反，我们创建一个“AI服务”模块，它定义了一个通用的 generate_story 函数。

我们会为每个AI模型创建一个独立的“提供者”（Provider）文件（如 gemini_provider.py, ernie_provider.py）。

app.py 会根据用户的请求（例如，通过IP判断地区或用户语言选择）来决定调用哪个“提供者”。

好处： 这种设计让添加、切换或替换AI模型变得极其简单，主逻辑无需任何改动。我们可以使用像 LangChain 这样的库来更优雅地管理这个抽象层。

文件结构 (File Structure v0.2):
/genesis-engine
|-- app.py             # Flask后端主程序
|-- requirements.txt   # 依赖库列表
|-- .env               # 存储API密钥的环境变量文件
|-- PLAN.md            # 我们的行动计划
|-- /providers         # AI模型抽象层
|   |-- __init__.py
|   |-- base_provider.py # 定义通用接口
|   |-- gemini_provider.py # Gemini的实现
|   |-- ernie_provider.py  # 文心一言的实现 (或其他国产模型)
|-- /templates
|   |-- index.html     # 前端主页面 (将包含简单的中/英切换)
|-- /static
|   |-- style.css
分步执行计划 (Step-by-Step Execution v0.2):
[ ] 步骤一：环境与架构设置

创建项目结构，编写 requirements.txt 和 .env.example 文件。

搭建“AI模型抽象层”，定义好通用的函数接口。

优先实现 gemini_provider.py，确保与Gemini 2.5 Flash的API调用畅通。

[ ] 步骤二：后端服务与API

搭建Flask基本服务，并连接“AI模型抽象层”。

创建 /generate-story API端点。

[ ] 步骤三：最简双语前端

创建 index.html，包含中/英两种语言的UI元素。可以用简单的JS根据浏览器语言或用户点击来切换显示。

[ ] 步骤四：连接与测试

完成前后端连接，实现完整的“输入 -> 生成 -> 显示”流程。

使用 pytest 和 requests 编写一个调用API的端到端测试，验证核心功能。

[ ] 步骤五：(可选) 集成第二个AI模型

在抽象层下实现一个国产大模型的“提供者”，并添加入口逻辑。