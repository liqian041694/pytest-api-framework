import requests
import logging

# 日志配置
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class RequestUtil:
    """统一请求封装：get/post/put/delete"""
    def __init__(self):
        self.session = requests.Session()
        # 可在这里加全局headers，如token
        # self.session.headers.update({"Authorization": "xxx"})

    def send_request(self, method, url, **kwargs):
        """
        :param method: get/post/put/delete
        :param url: 接口地址
        :param kwargs: 可传 json/data/headers/params
        :return: 响应对象
        """
        method = method.lower()
        logger.info(f"【请求】{method.upper()} {url}")
        logger.info(f"【参数】{kwargs}")

        try:
            if method == "get":
                resp = self.session.get(url,** kwargs)
            elif method == "post":
                resp = self.session.post(url, **kwargs)
            elif method == "put":
                resp = self.session.put(url,** kwargs)
            elif method == "delete":
                resp = self.session.delete(url, **kwargs)
            else:
                raise ValueError("不支持的请求方法")

            logger.info(f"【响应码】{resp.status_code}")
            logger.info(f"【响应体】{resp.text}")
            return resp

        except Exception as e:
            logger.error(f"【请求异常】{e}")
            raise