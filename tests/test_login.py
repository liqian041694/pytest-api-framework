import allure
import pytest
from common.requests_util import RequestUtil

# 实例化请求工具
req = RequestUtil()

# 接口地址（实际项目改成真实URL）
LOGIN_URL = "http://xxx.com/api/login"


@allure.epic("接口自动化实战")
@allure.feature("用户模块")
@allure.story("登录功能")
@allure.title("正确账号密码登录成功")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.smoke
@pytest.mark.login
def test_login_success():
    with allure.step("步骤1：构造请求数据"):
        data = {"username": "admin", "password": "123456"}

    with allure.step("步骤2：发送登录请求（调用封装）"):
        # 实际项目用下面真实请求，现在先模拟
        # resp = req.send_request("post", LOGIN_URL, json=data)
        # res_code = resp.status_code
        # res_body = resp.text

        # 模拟（你本地没接口，先跑通框架）
        res_code = 200
        res_body = '{"code":200,"msg":"success","token":"xxx"}'

    with allure.step("步骤3：断言结果"):
        assert res_code == 200

    # Allure附件
    allure.attach(str(data), "请求参数", allure.attachment_type.JSON)
    allure.attach(res_body, "响应数据", allure.attachment_type.JSON)
    allure.attach("登录成功，响应时间：200ms", "响应日志")


@allure.epic("接口自动化实战")
@allure.feature("用户模块")
@allure.story("登录功能")
@allure.title("错误密码登录失败")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.login
def test_login_fail():
    with allure.step("步骤1：构造错误数据"):
        data = {"username": "admin", "password": "wrong"}

    with allure.step("步骤2：发送请求"):
        # 模拟
        res_code = 400

    with allure.step("步骤3：断言失败"):
        assert res_code == 400