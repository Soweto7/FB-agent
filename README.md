# 🤖 Facebook AI Operator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![React 18](https://img.shields.io/badge/React-18-61DAFB.svg)](https://reactjs.org/)

An advanced, self-improving AI agent system designed to automate Facebook interactions through natural language. This is primarily a **Browser Extension-first** project, supported by a powerful Cloud Brain and a Local Execution engine.

## 🌟 Intention

The Facebook AI Operator is built to provide users with a seamless, "human-in-the-loop" automation experience. Instead of complex scripts, users simply tell the agent what they want to achieve (e.g., "Post a congratulatory message on John's wall for his new job"), and the agent handles the planning, navigation, and execution securely within the user's own browser session.

## 🏗️ Architecture

- **Cloud Brain** (Python/FastAPI): The "thinking" component. Uses OpenAI to translate natural language into structured execution plans and manages long-term memory.
- **Local Executor** (Python/Playwright): The "doing" component. Handles direct browser interaction, maintaining persistent sessions and cookies for seamless Facebook access.
- **Browser Extension** (React/TypeScript): The "interface". Provides a sleek, modern popup for users to command the agent and monitor its progress in real-time.

## 🚀 Getting Started

### Prerequisites

- **Python 3.11+**: For Cloud Brain and Local Executor.
- **Node.js & npm**: For building the Browser Extension.
- **OpenAI API Key**: Required for task planning and self-improvement features.
- **GitHub Token**: Required for automated code improvement commits.

### Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/yourusername/facebook-ai-agent.git
   cd facebook-ai-agent
   ```

2. **Configure Environment**:
   Copy `.env.example` to `.env` and fill in your keys.

3. **Start the Backend Services**:
   We recommend using Docker Compose for the easiest setup:
   ```bash
   docker-compose up --build
   ```
   Alternatively, run them manually:
   ```bash
   # Terminal 1: Cloud Brain
   cd cloud_brain && pip install -r requirements.txt && python main.py
   # Terminal 2: Local Executor
   cd local_executor && pip install -r requirements.txt && python main.py
   ```

4. **Build and Load the Browser Extension**:
   ```bash
   cd browser_extension
   npm install
   npm run build
   ```
   - Open Chrome and navigate to `chrome://extensions/`.
   - Enable **Developer mode**.
   - Click **Load unpacked** and select the `browser_extension/dist` folder (or the root `browser_extension` folder if you haven't built yet).

## 🛡️ Security

- **Local Session Persistence**: The Local Executor uses your local browser context, meaning it never needs to store your Facebook password.
- **Encrypted Tunnels**: All communication between the extension and backend services is designed to be secure.
- **Scoped Permissions**: The extension only requests the permissions necessary for task execution.

## 🧠 Self-Improving Engine

The agent doesn't just execute; it learns. The system can:
- **Auto-Review**: Analyze its own execution logs to improve future planning.
- **Auto-Refactor**: Optimize its own code and commit improvements back to GitHub.
- **Performance Analysis**: Monitor efficiency and confidence scores via the Cloud Brain Dashboard.

---

*Built with ❤️ for the AI community.*
