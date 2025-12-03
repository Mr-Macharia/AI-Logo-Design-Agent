# Contributing to AI Logo Design Agent

First off, thank you for considering contributing to AI Logo Design Agent! It's people like you that make this project such a great tool.

## Code of Conduct

By participating in this project, you are expected to uphold our Code of Conduct:
- Be respectful and inclusive
- Welcome newcomers and help them get started
- Focus on what is best for the community
- Show empathy towards other community members

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the issue list as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples to demonstrate the steps**
- **Describe the behavior you observed after following the steps**
- **Explain which behavior you expected to see instead and why**
- **Include logs and error messages**

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

- **Use a clear and descriptive title**
- **Provide a step-by-step description of the suggested enhancement**
- **Provide specific examples to demonstrate the steps**
- **Describe the current behavior and explain the behavior you expected to see**
- **Explain why this enhancement would be useful**

### Pull Requests

- Fill in the required template
- Do not include issue numbers in the PR title
- Follow the Python style guide (PEP 8)
- Include thoughtful comments in your code
- Write clear, descriptive commit messages
- Include tests when adding new features
- Update documentation when changing functionality

## Development Process

1. **Fork the repository**
2. **Create a new branch** from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes** and commit them:
   ```bash
   git commit -m "Add some feature"
   ```
4. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```
5. **Open a Pull Request**

### Development Setup

1. Install dependencies:
   ```bash
   pip install uv
   crewai install
   ```

2. Set up environment variables:
   ```bash
   cp .env.example .env
   # Add your API keys
   ```

3. Test your changes:
   ```bash
   crewai run
   ```

## Style Guidelines

### Python Code Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and single-purpose
- Maximum line length: 100 characters

### Git Commit Messages

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests after the first line

Example:
```
Add web scraping tool for competitor analysis

- Implement BeautifulSoup integration
- Add rate limiting for API calls
- Update documentation

Fixes #123
```

### YAML Configuration Style

- Use 2 spaces for indentation
- Keep descriptions clear and concise
- Follow existing agent/task patterns

## Project Structure

```
logo_design/
├── src/logo_design/      # Main source code
│   ├── crew.py           # Agent orchestration
│   ├── main.py           # Entry point
│   ├── config/           # YAML configurations
│   └── tools/            # Custom tools
├── knowledge/            # Brand knowledge base
├── results/              # Output files
└── tests/                # Test files
```

## Areas for Contribution

We especially welcome contributions in these areas:

- **New Tools**: Image generation, trademark checking, social media analysis
- **Agent Improvements**: Better prompts, new reasoning strategies
- **UI Development**: Web interface for brand input
- **Export Features**: SVG, Figma, Adobe Illustrator integration
- **Documentation**: Tutorials, examples, translations
- **Testing**: Unit tests, integration tests, edge cases

## Questions?

Feel free to open an issue with the tag `question` or reach out to the maintainers directly.

Thank you for contributing! 🎉
