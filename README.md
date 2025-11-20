# aws-bedrock-agentcore-agent-with-claude

[![PyPI - Version](https://img.shields.io/pypi/v/aws-bedrock-agentcore-agent-with-claude.svg)](https://pypi.org/project/aws-bedrock-agentcore-agent-with-claude)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/aws-bedrock-agentcore-agent-with-claude.svg)](https://pypi.org/project/aws-bedrock-agentcore-agent-with-claude)

An interactive streaming agent powered by Claude AI using the `claude-agent-sdk`. This agent allows you to have continuous conversations with Claude in your terminal with real-time streaming responses.

-----

## Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Docker](#docker)
- [Project Structure](#project-structure)
- [Development](#development)
- [License](#license)

## Features

- **Interactive Streaming Mode**: Have continuous back-and-forth conversations with Claude
- **Real-time Responses**: See Claude's responses stream in as they're generated
- **Simple Interface**: Easy-to-use command-line interface
- **Error Handling**: Graceful handling of interruptions and errors
- **Easy Exit**: Type `quit`, `exit`, or `q` to end the conversation

## Prerequisites

- Python 3.8 or higher
- [Hatch](https://hatch.pypa.io/) for environment management
- `claude-agent-sdk` (automatically installed in dev/server environments)

## Installation

### For Development

1. Clone the repository:

```bash
git clone https://github.com/yourusername/aws-bedrock-agentcore-agent-with-claude.git
cd aws-bedrock-agentcore-agent-with-claude
```

2. Create and set up the development environment:

```bash
hatch env create dev
```

## Usage

### Running the Interactive Agent

To start the interactive agent, run:

```bash
hatch run dev:app
```

Or using the server environment:

```bash
hatch run server:app
```

### Example Session

```
=== Claude Agent ===
Type your questions and press Enter. Type 'quit' or 'exit' to end the conversation.

You: What is 2+2?
Claude: 2+2 equals 4.

You: Can you explain what AI is?
Claude: AI, or Artificial Intelligence, refers to...

You: quit

Goodbye!
```

### Exit Commands

- `quit` - Exit the conversation
- `exit` - Exit the conversation
- `q` - Exit the conversation
- `Ctrl+C` - Interrupt and exit

## Docker

### Building the Docker Image

Build the Docker image with:

```bash
docker build -t claude-agent .
```

### Running with Docker

Run the agent in a Docker container:

```bash
docker run -it claude-agent
```

The container will automatically start the interactive agent using `hatch run server:app`.

### Docker Image Details

- **Base Image**: Python 3.11 slim
- **Includes**: Hatch, all project dependencies, and claude-agent-sdk
- **Entry Point**: `hatch run server:app`
- **Environment**: Uses the `server` Hatch environment
- **Size**: Optimized with `.dockerignore` to exclude unnecessary files

### Docker Compose (Optional)

You can also create a `docker-compose.yml` for easier management:

```yaml
version: '3.8'
services:
  claude-agent:
    build: .
    image: claude-agent
    stdin_open: true
    tty: true
```

Run with:

```bash
docker-compose up
```

## Project Structure

```
aws-bedrock-agentcore-agent-with-claude/
├── src/
│   └── aws_bedrock_agentcore_agent_with_claude/
│       ├── __init__.py
│       ├── __about__.py
│       └── agent/
│           └── agent.py          # Main interactive agent
├── tests/
│   └── __init__.py
├── pyproject.toml                # Project configuration with Hatch environments
├── README.md
└── LICENSE.txt
```

## Development

This project uses [Hatch](https://hatch.pypa.io/) for environment management and includes the following environments:

### Dev Environment

The `dev` environment includes `claude-agent-sdk` for development:

```bash
# Create the environment
hatch env create dev

# Run the agent
hatch run dev:app

# Access the environment shell
hatch -e dev shell
```

### Server Environment

The `server` environment is configured similarly for deployment:

```bash
# Run the agent in server environment
hatch run server:app
```

### Available Scripts

- `hatch run dev:app` - Run the interactive agent
- `hatch run server:app` - Run the agent in server environment
- `hatch run push <branch-name> <commit-message>` - Git workflow helper

## License

`aws-bedrock-agentcore-agent-with-claude` is distributed under the terms of the [MIT](https://spdx.org/licenses/MIT.html) license.
