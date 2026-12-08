import pytest
import requests

# 第一个测试用例：测 GET 请求
def test_get_user():
    url = "https://jsonplaceholder.typicode.com/users?id=1"
    response = requests.get(url)
    
    # 断言
    assert response.status_code == 200, "状态码不是200"
    assert response.json()[0]["username"] == "Bret", "用户名不对！"

# 第二个测试用例：测 POST 请求
def test_create_post():
    post_url = "https://jsonplaceholder.typicode.com/posts"
    my_data = {"title": "pytest测试", "userId": 1}
    response = requests.post(post_url, json=my_data)
    
    # 断言
    assert response.status_code == 201, "创建失败"