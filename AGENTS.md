# Agent Instructions for Facebook AI Operator

## Development Standards

- **Backend**: Use Python 3.11+ with FastAPI. Follow PEP 8 styles.
- **Frontend**: Use React with TypeScript. Use functional components and hooks.
- **Automation**: Use Playwright for all browser-related tasks.

## Project Structure

- `cloud_brain/`: Contains the AI logic. Always ensure the Dockerfile is updated if new dependencies are added.
- `local_executor/`: Handles browser interaction. Keep this component lightweight.
- `browser_extension/`: The user-facing part. Ensure it stays secure and only communicates with the Local Executor.

## Security Directives

- Never store credentials in the codebase.
- Use environment variables for sensitive information.
- All communications between components should be encrypted.

## UI/UX Standards

- Use the styles defined in `browser_extension/src/popup.tsx` for extension updates.
- The Cloud Brain dashboard resides in `cloud_brain/dashboard/index.html` and should follow the professional dark-theme aesthetic.

## Self-Improvement Guidelines

- Add new analysis tools to `cloud_brain/self_improvement/`.
- Ensure all automated improvements are reviewed via the `CodeReviewAgent`.
- All repository interactions should use the `GitHubIntegration` class in `cloud_brain/github_utils.py`.
