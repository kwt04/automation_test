import requests

# --- 测试 GET 接口 ---
url = "https://jsonplaceholder.typicode.com/users?id=1"
response = requests.get(url)

print(f"状态码是: {response.status_code}")
assert response.status_code == 200, "接口报错了，状态码不是200！"
print("GET 请求测试通过！")

# --- 测试 POST 接口 ---
post_url = "https://jsonplaceholder.typicode.com/posts"
my_data = {"title": "我用Python发的", "userId": 1}
post_response = requests.post(post_url, json=my_data)

print(f"POST请求状态码: {post_response.status_code}")
assert post_response.status_code == 201, "创建数据失败！"
print("POST 请求测试通过！")


# 新测试
import requests

# 1. 发送 GET 请求
url = "https://jsonplaceholder.typicode.com/users?id=1"
response = requests.get(url)

# 2. 把返回的“文本”转换成 Python 的“字典”
json_data = response.json()

# 3. 从字典里提取我们需要的数据
print("服务器返回的完整数据:", json_data)
print("提取出来的用户名:", json_data[0]["username"])
print("提取出来的邮箱:", json_data[0]["email"])

# 4. 断言：检查提取出来的用户名是不是 'Bret'
assert json_data[0]["username"] == "Bret", "用户名不对！"
print("数据校验通过！")
print("\n--- 测试带请求头的接口 ---")

# 1. 准备你的“门票”（假装你登录拿到的 Token）
my_headers = {
    "Authorization": "Bearer my_secret_token_123",
    "User-Agent": "My-Python-Test-Script"
}

# 2. 发送请求时，把门票一起带上 (注意那个 headers 参数)
header_url = "https://jsonplaceholder.typicode.com/posts/1"
header_response = requests.get(header_url, headers=my_headers)

# 3. 验证结果
print(f"带请求头的状态码: {header_response.status_code}")
assert header_response.status_code == 200, "带请求头访问失败！"
print("带请求头请求测试通过！")