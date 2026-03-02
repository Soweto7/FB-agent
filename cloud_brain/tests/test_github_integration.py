import pytest
from github_utils import GitHubIntegration

@pytest.mark.asyncio
async def test_github_integration_mock_no_token():
    gi = GitHubIntegration(token=None)
    res = await gi.create_branch("owner/repo", "test-branch")
    assert res["status"] == "mock"

@pytest.mark.asyncio
async def test_github_integration_init():
    gi = GitHubIntegration(token="test_token")
    assert gi.token == "test_token"
    assert "token test_token" in gi.headers["Authorization"]
