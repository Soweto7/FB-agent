import os
import httpx
from typing import Optional

class GitHubIntegration:
    def __init__(self, token: Optional[str] = None):
        self.token = token or os.getenv("GITHUB_TOKEN")
        self.api_url = "https://api.github.com"
        self.headers = {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json"
        }

    async def create_branch(self, repo: str, branch_name: str, base_branch: str = "main"):
        if not self.token:
            return {"status": "mock", "branch": branch_name}

        async with httpx.AsyncClient() as client:
            # Get base branch SHA
            resp = await client.get(f"{self.api_url}/repos/{repo}/git/ref/heads/{base_branch}", headers=self.headers)
            sha = resp.json()["object"]["sha"]

            # Create new ref
            data = {"ref": f"refs/heads/{branch_name}", "sha": sha}
            resp = await client.post(f"{self.api_url}/repos/{repo}/git/refs", headers=self.headers, json=data)
            return resp.json()

    async def commit_code(self, repo: str, branch: str, path: str, content: str, message: str):
        if not self.token:
            return {"status": "mock", "commit_sha": "abc12345"}

        async with httpx.AsyncClient() as client:
            # Get file SHA if it exists
            sha = None
            resp = await client.get(f"{self.api_url}/repos/{repo}/contents/{path}?ref={branch}", headers=self.headers)
            if resp.status_code == 200:
                sha = resp.json()["sha"]

            data = {
                "message": message,
                "content": content, # Should be base64 encoded in real use
                "branch": branch
            }
            if sha:
                data["sha"] = sha

            resp = await client.put(f"{self.api_url}/repos/{repo}/contents/{path}", headers=self.headers, json=data)
            return resp.json()

    async def create_pull_request(self, repo: str, title: str, body: str, head: str, base: str = "main"):
        if not self.token:
            return {"status": "mock", "pr_url": "https://github.com/pull/1"}

        async with httpx.AsyncClient() as client:
            data = {"title": title, "body": body, "head": head, "base": base}
            resp = await client.post(f"{self.api_url}/repos/{repo}/pulls", headers=self.headers, json=data)
            return resp.json()

github_integration = GitHubIntegration()
