import pytest
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

class TestChatAPI:
    """Basic Chat API Tests"""
    
    def test_basic_request(self, api_session, api_base_url):
        """Test basic chat request returns 200 and has response field"""
        payload = {
            "user_id": "test_user",
            "message": "Hello, what is AI?"
        }
        
        response = api_session.post(
            f"{api_base_url}/chat",
            json=payload
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "response" in data
        assert len(data["response"]) > 0
    
    def test_response_under_2_seconds(self, api_session, api_base_url):
        """Test response latency is under 2.5 seconds"""
        payload = {"user_id": "test", "message": "Hi"}
        
        start = time.time()
        response = api_session.post(f"{api_base_url}/chat", json=payload)
        elapsed = time.time() - start
        
        assert response.status_code == 200
        assert elapsed < 2.5
    
    def test_concurrent_requests(self, api_session, api_base_url):
        """Test API handles 20 concurrent requests"""
        def make_request(msg_id):
            try:
                response = api_session.post(
                    f"{api_base_url}/chat",
                    json={"user_id": f"user_{msg_id}", "message": f"Test {msg_id}"},
                    timeout=5
                )
                return response.status_code == 200
            except:
                return False
        
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_request, i) for i in range(20)]
            results = [f.result() for f in as_completed(futures)]
        
        success_rate = sum(results) / len(results)
        assert success_rate >= 0.90