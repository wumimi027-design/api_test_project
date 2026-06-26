# 怎么用 requests 库发送真实的网络请求
import pytest

@pytest.fixture(scope="session")
def base_url():
    return "https://jsonplaceholder.typicode.com"