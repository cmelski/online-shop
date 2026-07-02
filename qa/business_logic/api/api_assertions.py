def api_assert(response):
    assert response['response'].status_code == response['expected_status_code']
    assert response['response'].elapsed.total_seconds() <= response['expected_response_time']
