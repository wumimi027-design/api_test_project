import pytest
import requests

@pytest.mark.parametrize("post_id", [1, 2, 3, 5, 10])
def test_get_single_post(base_url, post_id):
    response = requests.get(f"{base_url}/posts/{post_id}")
    
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == post_id
    assert isinstance(data["title"], str)
    assert isinstance(data["body"], str)
    assert len(data["title"]) > 0
    print(f"\n返回的数据: {data}") 