# conftest.py
import pytest
from config import TOKEN
# 这是一个夹具，名叫 get_headers
@pytest.fixture()
def get_headers():
    print("\n[前置动作] 正在自动组装请求头...")
    
    # 组装请求头
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "User-Agent": "My-Pytest-Framework"
    }
    
    # 把组装好的结果，交出去
    return headers