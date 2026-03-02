# Facebook AI Operator

An AI-powered agent system for Facebook automation, designed with security and efficiency in mind.

## Architecture

- **Cloud Brain**: AI Planner + Memory Engine (Python, OpenAI).
- **Local Executor**: Browser Automation Agent (Python, FastAPI, Playwright).
- **Browser Extension**: React-based user interface (TypeScript).

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js & npm
- Docker (for Cloud Brain)

### Setup

1. **Cloud Brain**:
   ```bash
   cd cloud_brain
   pip install -r requirements.txt
   python main.py
   ```

2. **Local Executor**:
   ```bash
   cd local_executor
   pip install -r requirements.txt
   python main.py
   ```

3. **Browser Extension**:
   ```bash
   cd browser_extension
   npm install
   npm run build
   ```

## Security

- Local-only credential storage.
- Encrypted tunnel between components.
- Zero storage of Facebook passwords.

## UI/UX

- **Browser Extension Popup**: Modern dark-themed interface for natural language task entry and status monitoring.
- **Cloud Brain Dashboard**: Professional web-based dashboard for performance monitoring, memory management, and live execution logging.

Generated designs are available in the `stitch` project.

## Self-Improving Engine

The Cloud Brain is now equipped with a self-improvement module (`cloud_brain/self_improvement/`) that can:
- Perform automated code reviews.
- Suggest and apply refactorings.
- Analyze system performance.

## GitHub Integration

The system now supports direct repository access for:
- Automated commits of code improvements.
- Creating branches and pull requests for human review.
