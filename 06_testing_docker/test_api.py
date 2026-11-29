"""API tests. Ask for `client` or `auth_headers` by argument name.

    response = client.post("/posts", json={...}, headers=auth_headers)
    assert response.status_code == 201
    assert response.json()["title"] == "First"
"""

import pytest


def test_list_is_empty_at_start(client):
    pytest.fail("TODO")


def test_create_post(client, auth_headers):
    pytest.fail("TODO")


def test_create_post_without_token(client):
    pytest.fail("TODO")


def test_login_wrong_password(client, auth_headers):
    pytest.fail("TODO")


def test_missing_post(client):
    pytest.fail("TODO")


def test_delete_post(client, auth_headers):
    """Delete, then confirm it is gone."""
    pytest.fail("TODO")
