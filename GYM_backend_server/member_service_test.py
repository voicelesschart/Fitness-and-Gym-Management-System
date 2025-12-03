import member_service as server


def test_search_members_by_name_success(requests_mock):
    mock_data = [{"id": 1, "name": "John Doe", "age": 30}]
    requests_mock.get("http://example.com/members?name=John", json=mock_data, status_code=200)
    response = server.search_members_by_name("John")
    assert response == mock_data


def test_search_members_by_name_failure(requests_mock):
    requests_mock.get("http://example.com/members?name=Unknown", status_code=500)
    response = server.search_members_by_name("Unknown")
    assert response == {"error": "Failed to search members", "status_code": 500}


def test_paginate_members_success(requests_mock):
    mock_data = [{"id": 4, "name": "Bob Brown", "age": 35}]
    page = 1
    limit = 1
    requests_mock.get(f"http://example.com/members?_page={page}&_limit={limit}", json=mock_data, status_code=200)
    response = server.paginate_members(page, limit)
    assert response == mock_data


def test_paginate_members_failure(requests_mock):
    page = 2
    limit = 1
    requests_mock.get(f"http://example.com/members?_page={page}&_limit={limit}", status_code=500)
    response = server.paginate_members(page, limit)
    assert response == {"error": "Failed to paginate members", "status_code": 500}
    