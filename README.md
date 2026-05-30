# Pytest 接口自动化测试框架
基于 Python + Pytest + Requests + Allure 实现的接口自动化项目。

## 运行命令
```bash
pip install -r requirements.txt
pytest tests/ --alluredir=./allure-results
allure serve ./allure-results
```
## 项目功能
- 封装 HTTP 请求
- 接口自动化测试
- Allure 可视化报告
- 用例分层、优先级、步骤展示