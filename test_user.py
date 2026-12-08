# test_user.py
import requests
from config import BASE_URL

# 重点在这里：括号里加了 get_headers
def test_get_user(get_headers):
    url = f"{BASE_URL}/users?id=1"
    
    # 看看服务生递过来的请求头长啥样
    print(f"\n看看拿到的请求头: {get_headers}")
    
    # 发请求时，把服务生递过来的请求头带上
    response = requests.get(url, headers=get_headers)
    
    assert response.status_code == 200, "状态码不是200"
    assert response.json()[0]["username"] == "Bret", "用户名不对！"