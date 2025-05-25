# Dotloop Deployment Commands Reference

Quick reference for all deployment-related commands for the Dotloop Python API wrapper project.

## 🚀 Version Management

### Check Current Version
```bash
python scripts/bump_version.py --current
```

### Preview Version Bump (Dry Run)
```bash
python scripts/bump_version.py --dry-run patch   # Preview patch bump
python scripts/bump_version.py --dry-run minor   # Preview minor bump
python scripts/bump_version.py --dry-run major   # Preview major bump
```

### Execute Version Bump
```bash
python scripts/bump_version.py patch   # Bug fixes (1.0.0 → 1.0.1)
python scripts/bump_version.py minor   # New features (1.0.0 → 1.1.0)
python scripts/bump_version.py major   # Breaking changes (1.0.0 → 2.0.0)
```

## 📦 Package Building

### Install Build Dependencies
```bash
pip install build twine
```

### Build Package
```bash
python -m build
```

### Check Package
```bash
twine check dist/*
```

### Clean Build Artifacts
```bash
rm -rf dist/ build/ *.egg-info
```

## 🧪 Testing and Quality

### Install Development Dependencies
```bash
pip install -e ".[dev]"
```

### Run Tests
```bash
pytest                                    # Basic test run
pytest -v                               # Verbose output
pytest --cov=dotloop                    # With coverage
pytest --cov=dotloop --cov-fail-under=100  # Enforce 100% coverage
pytest --cov=dotloop --cov-report=html  # HTML coverage report
```

### Code Quality Checks
```bash
# Format code
black dotloop tests

# Check formatting (without changes)
black --check dotloop tests

# Sort imports
isort dotloop tests

# Check import sorting (without changes)
isort --check-only dotloop tests

# Lint code
flake8 dotloop tests

# Type checking
mypy dotloop

# All quality checks at once
black --check dotloop tests && \
isort --check-only dotloop tests && \
flake8 dotloop tests && \
mypy dotloop
```

### Security Scanning
```bash
# Security analysis
bandit -r dotloop

# Vulnerability check
safety check

# Both security checks
bandit -r dotloop && safety check
```

## 🔧 Development Setup

### Initial Setup
```bash
# Clone repository
git clone https://github.com/theperrygroup/dotloop.git
cd dotloop

# Install in development mode
pip install -e ".[dev]"

# Install pre-commit hooks
pre-commit install
```

### Pre-commit Hooks
```bash
# Install pre-commit
pip install pre-commit

# Install hooks
pre-commit install

# Run hooks manually
pre-commit run --all-files

# Update hook versions
pre-commit autoupdate
```

## 🚢 Deployment

### Automated Deployment (Recommended)
```bash
# 1. Prepare release
git add .
git commit -m "Prepare for release"
git push origin main

# 2. Bump version (triggers CI/CD)
python scripts/bump_version.py patch

# 3. Monitor deployment
# Check: https://github.com/theperrygroup/dotloop/actions
# Verify: https://pypi.org/project/dotloop/
```

### Manual Deployment (Emergency)
```bash
# Build package
python -m build

# Check package
twine check dist/*

# Upload to PyPI
twine upload dist/* --username __token__ --password $PYPI_API_TOKEN
```

### Test PyPI Upload (Optional)
```bash
# Upload to Test PyPI first
twine upload --repository testpypi dist/*

# Install from Test PyPI
pip install --index-url https://test.pypi.org/simple/ dotloop
```

## 🔍 Verification

### Verify Local Installation
```bash
# Install from local build
pip install dist/dotloop-*.whl

# Test import
python -c "import dotloop; print(dotloop.__version__)"
```

### Verify PyPI Installation
```bash
# Install from PyPI
pip install dotloop

# Test import
python -c "import dotloop; print(dotloop.__version__)"
```

### Verify Package Contents
```bash
# Extract and examine wheel
unzip -l dist/dotloop-*.whl

# Extract and examine source distribution
tar -tzf dist/dotloop-*.tar.gz
```

## 🐛 Troubleshooting

### Fix Common Issues
```bash
# Clean all build artifacts
rm -rf dist/ build/ *.egg-info .pytest_cache/ .mypy_cache/ htmlcov/

# Reset git if version bump fails
git reset --hard HEAD~1
git tag -d v1.0.1  # Replace with actual tag

# Fix import issues
pip install -e ".[dev]" --force-reinstall

# Update dependencies
pip install --upgrade pip setuptools wheel build twine
```

### Debug Version Bump Script
```bash
# Check git status
git status

# Check current version
python scripts/bump_version.py --current

# Test with dry run
python scripts/bump_version.py --dry-run patch

# Check git configuration
git config user.name
git config user.email
```

## 📊 Monitoring

### Check GitHub Actions
```bash
# View workflow status
open https://github.com/theperrygroup/dotloop/actions

# Check specific workflow run
gh run list  # If GitHub CLI is installed
```

### Check PyPI Status
```bash
# View package on PyPI
open https://pypi.org/project/dotloop/

# Check package info
pip show dotloop
```

### Check Coverage
```bash
# Generate coverage report
pytest --cov=dotloop --cov-report=html

# Open coverage report
open htmlcov/index.html
```

## 🔄 Maintenance

### Update Dependencies
```bash
# Check outdated packages
pip list --outdated

# Update development dependencies
pip install --upgrade pip setuptools wheel build twine pytest black isort flake8 mypy

# Update pre-commit hooks
pre-commit autoupdate
```

### Clean Development Environment
```bash
# Remove all cache and build files
find . -type d -name "__pycache__" -exec rm -rf {} +
find . -type d -name "*.egg-info" -exec rm -rf {} +
rm -rf .pytest_cache/ .mypy_cache/ htmlcov/ dist/ build/
```

## 📝 Documentation

### Generate Documentation
```bash
# Install documentation dependencies
pip install ".[docs]"

# Build documentation (when implemented)
cd docs/
make html
```

### Update Documentation
```bash
# Update README.md with new features
# Update CHANGELOG.md with release notes
# Update API documentation as needed
```

## 🎯 Quick Start Commands

### New Developer Setup
```bash
git clone https://github.com/theperrygroup/dotloop.git
cd dotloop
pip install -e ".[dev]"
pre-commit install
pytest
```

### Release Process
```bash
# Test everything
pytest --cov=dotloop --cov-fail-under=100
black --check dotloop tests
isort --check-only dotloop tests
flake8 dotloop tests
mypy dotloop

# Release
python scripts/bump_version.py patch
```

### Emergency Hotfix
```bash
# Quick fix and release
git checkout main
# Make fixes
git add .
git commit -m "Hotfix: description"
python scripts/bump_version.py patch
```

---

This command reference provides quick access to all deployment and development commands for the Dotloop project. 