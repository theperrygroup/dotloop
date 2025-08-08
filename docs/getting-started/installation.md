# Installation & Setup

This guide will help you install and set up the Dotloop Python API wrapper in your project.

## Requirements

- Python 3.8 or higher
- pip (Python package installer)
- A Dotloop API account and access token

## Installation

### Install from PyPI (Recommended)

```bash
pip install dotloop
```

### Install with Development Dependencies

If you plan to contribute to the project or run tests:

```bash
pip install dotloop[dev]
```

### Install from Source

For the latest development version:

```bash
git clone https://github.com/theperrygroup/dotloop.git
cd dotloop
pip install -e .
```

## Verify Installation

After installation, verify that the package is working correctly:

```python
import dotloop
print(f"Dotloop version: {dotloop.__version__}")

# Test basic import
from dotloop import DotloopClient
client = DotloopClient()
print("Installation successful!")
```

## Virtual Environment (Recommended)

It's recommended to use a virtual environment to avoid dependency conflicts:

### Using venv

```bash
# Create virtual environment
python -m venv dotloop-env

# Activate virtual environment
# On macOS/Linux:
source dotloop-env/bin/activate
# On Windows:
dotloop-env\Scripts\activate

# Install dotloop
pip install dotloop
```

### Using conda

```bash
# Create conda environment
conda create -n dotloop-env python=3.11
conda activate dotloop-env

# Install dotloop
pip install dotloop
```

## Dependencies

The Dotloop wrapper has minimal dependencies:

### Core Dependencies
- **requests** (>=2.25.0) - HTTP library for API calls
- **python-dotenv** (>=0.19.0) - Environment variable management
- **pydantic** (>=2.0.0) - Data validation and serialization

### Development Dependencies
- **pytest** (>=7.0.0) - Testing framework
- **pytest-cov** (>=4.0.0) - Coverage reporting
- **pytest-mock** (>=3.10.0) - Mocking for tests
- **responses** (>=0.23.0) - HTTP request mocking
- **black** (>=23.0.0) - Code formatting
- **flake8** (>=6.0.0) - Linting
- **mypy** (>=1.0.0) - Type checking
- **isort** (>=5.12.0) - Import sorting

## Environment Setup

### Environment Variables

Create a `.env` file in your project root:

```bash
# .env file
DOTLOOP_API_KEY=your_access_token_here
DOTLOOP_BASE_URL=https://api-gateway.dotloop.com/public/v2  # Optional
```

### Configuration File

Alternatively, you can create a configuration file:

```python
# config.py
import os
from dotenv import load_dotenv

load_dotenv()

DOTLOOP_CONFIG = {
    'api_key': os.getenv('DOTLOOP_API_KEY'),
    'base_url': os.getenv('DOTLOOP_BASE_URL', 'https://api-gateway.dotloop.com/public/v2'),
    'timeout': 30,
    'max_retries': 3
}
```

## IDE Setup

### VS Code

For optimal development experience with VS Code:

1. Install the Python extension
2. Configure your workspace settings:

```json
{
    "python.defaultInterpreterPath": "./dotloop-env/bin/python",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black",
    "python.sortImports.args": ["--profile", "black"],
    "editor.formatOnSave": true
}
```

### PyCharm

For PyCharm users:

1. Set the project interpreter to your virtual environment
2. Enable type checking in Settings > Editor > Inspections > Python
3. Configure Black as the code formatter

## Troubleshooting

### Common Installation Issues

#### SSL Certificate Errors

If you encounter SSL certificate errors:

```bash
pip install --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host files.pythonhosted.org dotloop
```

#### Permission Errors

On macOS/Linux, if you get permission errors:

```bash
pip install --user dotloop
```

#### Dependency Conflicts

If you have dependency conflicts:

```bash
pip install --upgrade pip
pip install --force-reinstall dotloop
```

### Version Compatibility

The Dotloop wrapper supports Python 3.8+. If you're using an older Python version:

```bash
# Check your Python version
python --version

# Upgrade Python (using pyenv)
pyenv install 3.11.0
pyenv global 3.11.0
```

### Import Errors

If you encounter import errors after installation:

```python
# Check if the package is properly installed
import sys
print(sys.path)

# Verify dotloop installation
import pkg_resources
print(pkg_resources.get_distribution("dotloop").version)
```

## Next Steps

After successful installation:

1. [Set up authentication](authentication.md)
2. [Follow the quick start guide](quickstart.md)
3. [Review the API reference](../api-reference/client.md)

## Getting Help

If you encounter issues during installation:

- Check the [troubleshooting section](#troubleshooting) above
- Review [GitHub Issues](https://github.com/theperrygroup/dotloop/issues)
- Contact support at dev@theperry.group 