# Contributing to 2-Bit ALU Simulator

Thank you for your interest in contributing to the 2-Bit ALU Simulator project! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork locally
3. Create a new branch for your feature or fix
4. Make your changes
5. Add tests for new functionality
6. Ensure all tests pass
7. Submit a pull request

## Development Setup

### Prerequisites
- Python 3.8 or higher
- pip
- git

### Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/2-bit-alu.git
cd 2-bit-alu

# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install -e ".[dev]"
```

### Running Tests
```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_alu_simulator.py
```

### Code Quality
```bash
# Format code
black src/ tests/

# Lint code
flake8 src/ tests/

# Type checking (if using mypy)
mypy src/
```

## Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to all public functions and classes
- Keep functions small and focused
- Write comprehensive tests for new functionality

## Testing Guidelines

- Write tests for all new functionality
- Ensure test coverage is maintained or improved
- Use descriptive test names
- Test both valid and invalid inputs
- Test edge cases

## Documentation

- Update README.md if adding new features
- Add docstrings to new functions and classes
- Update hardware documentation if circuit changes are made
- Include examples for new functionality

## Hardware Contributions

If contributing to the hardware design:

- Provide clear circuit diagrams
- Include component lists with part numbers
- Document any design decisions
- Include testing procedures
- Update the bill of materials

## Pull Request Process

1. Ensure your code follows the project's style guidelines
2. Update documentation as needed
3. Add tests for new functionality
4. Ensure all tests pass
5. Update the CHANGELOG.md if applicable
6. Submit a pull request with a clear description

## Issue Reporting

When reporting issues:

- Use the issue template
- Provide clear steps to reproduce
- Include system information
- Add screenshots if applicable
- Check if the issue has already been reported

## License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

## Questions?

If you have questions about contributing, please open an issue or contact the maintainers.