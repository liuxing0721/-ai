# AI Agent Task Project

这是一个示例项目：**智能 AI 代理任务助手**，可以自动选择模型执行任务，记录 Token 消耗，并提供简单前端展示。

## 功能
- 智能选模型：技术类任务使用 GPT-5.4，高效任务使用 GPT-5.4-mini
- Token 消耗优化
- 日志记录每次任务和消耗
- 前端网页直接调用后端 API

## 安装
```bash
git clone <你的仓库地址>
cd ai_agent_project_github/backend
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate    # Windows
pip install -r requirements.txt
```

## 使用
1. 设置 API Key:
```bash
echo "OPENAI_API_KEY=你的API_KEY" > .env
```

2. 启动后端:
```bash
python main.py
```

3. 打开 `frontend/index.html`，输入任务内容，点击提交即可。

## 贡献
欢迎 Fork 和提交 Issues / Pull Requests。
