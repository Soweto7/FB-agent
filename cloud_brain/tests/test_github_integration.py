from github_utils import GitHubIntegration

def test_github_integration_mock():
    gi = GitHubIntegration(token="mock_token")
    branch_res = gi.create_branch("repo", "new-branch")
    assert branch_res["status"] == "success"

    commit_res = gi.commit_code("repo", "new-branch", "file.py", "print(1)", "feat: test")
    assert commit_res["status"] == "success"

    pr_res = gi.create_pull_request("repo", "title", "body", "new-branch")
    assert pr_res["status"] == "success"
