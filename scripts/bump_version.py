#!/usr/bin/env python3
"""Version bump script for the Dotloop project.

This script handles semantic versioning updates, git operations, and validation.
It updates both pyproject.toml and the package __init__.py file.

Usage:
    python scripts/bump_version.py major
    python scripts/bump_version.py minor  
    python scripts/bump_version.py patch
    python scripts/bump_version.py --current  # Show current version
    python scripts/bump_version.py --dry-run patch  # Preview changes
"""

import argparse
import re
import subprocess
import sys
from pathlib import Path
from typing import Optional, Tuple


class VersionBumper:
    """Handles version bumping operations for the project."""

    def __init__(self, project_root: Optional[Path] = None) -> None:
        """Initialize the version bumper.
        
        Args:
            project_root: Path to the project root directory
        """
        self.project_root = project_root or Path(__file__).parent.parent
        self.pyproject_path = self.project_root / "pyproject.toml"
        self.init_path = self.project_root / "dotloop" / "__init__.py"
        
        # Validate paths exist
        if not self.pyproject_path.exists():
            raise FileNotFoundError(f"pyproject.toml not found at {self.pyproject_path}")
        if not self.init_path.exists():
            raise FileNotFoundError(f"__init__.py not found at {self.init_path}")

    def get_current_version(self) -> str:
        """Get the current version from pyproject.toml.
        
        Returns:
            Current version string
            
        Raises:
            ValueError: If version not found or invalid format
        """
        content = self.pyproject_path.read_text(encoding="utf-8")
        
        # Look for version in pyproject.toml
        version_match = re.search(r'^version\s*=\s*["\']([^"\']+)["\']', content, re.MULTILINE)
        if not version_match:
            raise ValueError("Version not found in pyproject.toml")
        
        version = version_match.group(1)
        
        # Validate semantic version format
        if not re.match(r'^\d+\.\d+\.\d+$', version):
            raise ValueError(f"Invalid version format: {version}. Expected MAJOR.MINOR.PATCH")
        
        return version

    def parse_version(self, version: str) -> Tuple[int, int, int]:
        """Parse a semantic version string into components.
        
        Args:
            version: Version string in MAJOR.MINOR.PATCH format
            
        Returns:
            Tuple of (major, minor, patch) integers
            
        Raises:
            ValueError: If version format is invalid
        """
        try:
            parts = version.split('.')
            if len(parts) != 3:
                raise ValueError("Version must have exactly 3 parts")
            
            major, minor, patch = map(int, parts)
            return major, minor, patch
        except ValueError as e:
            raise ValueError(f"Invalid version format '{version}': {e}") from e

    def bump_version(self, current_version: str, bump_type: str) -> str:
        """Bump version according to semantic versioning rules.
        
        Args:
            current_version: Current version string
            bump_type: Type of bump ('major', 'minor', 'patch')
            
        Returns:
            New version string
            
        Raises:
            ValueError: If bump_type is invalid
        """
        major, minor, patch = self.parse_version(current_version)
        
        if bump_type == "major":
            return f"{major + 1}.0.0"
        elif bump_type == "minor":
            return f"{major}.{minor + 1}.0"
        elif bump_type == "patch":
            return f"{major}.{minor}.{patch + 1}"
        else:
            raise ValueError(f"Invalid bump type: {bump_type}. Must be 'major', 'minor', or 'patch'")

    def update_pyproject_toml(self, new_version: str, dry_run: bool = False) -> None:
        """Update version in pyproject.toml.
        
        Args:
            new_version: New version string
            dry_run: If True, don't actually write the file
        """
        content = self.pyproject_path.read_text(encoding="utf-8")
        
        # Replace version line
        new_content = re.sub(
            r'^(version\s*=\s*["\'])[^"\']+(["\'])',
            rf'\g<1>{new_version}\g<2>',
            content,
            flags=re.MULTILINE
        )
        
        if content == new_content:
            raise ValueError("Failed to update version in pyproject.toml")
        
        if not dry_run:
            self.pyproject_path.write_text(new_content, encoding="utf-8")
            print(f"✓ Updated pyproject.toml version to {new_version}")
        else:
            print(f"[DRY RUN] Would update pyproject.toml version to {new_version}")

    def update_init_py(self, new_version: str, dry_run: bool = False) -> None:
        """Update version in package __init__.py.
        
        Args:
            new_version: New version string
            dry_run: If True, don't actually write the file
        """
        content = self.init_path.read_text(encoding="utf-8") if self.init_path.exists() else ""
        
        # Check if __version__ already exists
        version_pattern = r'^__version__\s*=\s*["\'][^"\']*["\']'
        version_line = f'__version__ = "{new_version}"'
        
        if re.search(version_pattern, content, re.MULTILINE):
            # Replace existing version
            new_content = re.sub(
                version_pattern,
                version_line,
                content,
                flags=re.MULTILINE
            )
        else:
            # Add version at the top of the file
            if content.strip():
                new_content = f'"""Dotloop API Python wrapper."""\n\n{version_line}\n\n{content}'
            else:
                new_content = f'"""Dotloop API Python wrapper."""\n\n{version_line}\n'
        
        if not dry_run:
            self.init_path.write_text(new_content, encoding="utf-8")
            print(f"✓ Updated __init__.py version to {new_version}")
        else:
            print(f"[DRY RUN] Would update __init__.py version to {new_version}")

    def run_git_command(self, command: list[str], dry_run: bool = False) -> str:
        """Run a git command and return output.
        
        Args:
            command: Git command as list of strings
            dry_run: If True, don't actually run the command
            
        Returns:
            Command output
            
        Raises:
            subprocess.CalledProcessError: If git command fails
        """
        if dry_run:
            print(f"[DRY RUN] Would run: git {' '.join(command[1:])}")
            return ""
        
        try:
            result = subprocess.run(
                command,
                cwd=self.project_root,
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except subprocess.CalledProcessError as e:
            print(f"Git command failed: {e}")
            print(f"Error output: {e.stderr}")
            raise

    def check_git_status(self) -> None:
        """Check if git working directory is clean.
        
        Raises:
            RuntimeError: If working directory has uncommitted changes
        """
        try:
            output = self.run_git_command(["git", "status", "--porcelain"])
            if output:
                raise RuntimeError(
                    "Working directory has uncommitted changes. "
                    "Please commit or stash changes before bumping version."
                )
        except subprocess.CalledProcessError:
            print("Warning: Could not check git status. Proceeding anyway.")

    def create_git_tag(self, version: str, dry_run: bool = False) -> None:
        """Create and push git tag for the new version.
        
        Args:
            version: Version string for the tag
            dry_run: If True, don't actually create/push the tag
        """
        tag_name = f"v{version}"
        
        # Create tag
        self.run_git_command(
            ["git", "tag", "-a", tag_name, "-m", f"Release version {version}"],
            dry_run=dry_run
        )
        
        if not dry_run:
            print(f"✓ Created git tag {tag_name}")

    def commit_and_push(self, version: str, dry_run: bool = False) -> None:
        """Commit version changes and push to repository.
        
        Args:
            version: Version string for commit message
            dry_run: If True, don't actually commit/push
        """
        # Add changed files
        self.run_git_command(["git", "add", "pyproject.toml", "dotloop/__init__.py"], dry_run=dry_run)
        
        # Commit changes
        commit_message = f"Bump version to {version}"
        self.run_git_command(["git", "commit", "-m", commit_message], dry_run=dry_run)
        
        if not dry_run:
            print(f"✓ Committed version bump to {version}")
        
        # Push changes
        self.run_git_command(["git", "push"], dry_run=dry_run)
        
        if not dry_run:
            print("✓ Pushed changes to repository")
        
        # Push tags
        self.run_git_command(["git", "push", "--tags"], dry_run=dry_run)
        
        if not dry_run:
            print("✓ Pushed tags to repository")

    def bump(self, bump_type: str, dry_run: bool = False) -> None:
        """Perform complete version bump process.
        
        Args:
            bump_type: Type of version bump ('major', 'minor', 'patch')
            dry_run: If True, preview changes without making them
        """
        print(f"🚀 Starting version bump ({bump_type})")
        
        # Check git status (skip in dry run)
        if not dry_run:
            print("📋 Checking git status...")
            self.check_git_status()
        
        # Get current version
        current_version = self.get_current_version()
        print(f"📦 Current version: {current_version}")
        
        # Calculate new version
        new_version = self.bump_version(current_version, bump_type)
        print(f"📦 New version: {new_version}")
        
        if dry_run:
            print("\n🔍 DRY RUN MODE - No changes will be made")
        
        # Update files
        print("📝 Updating version files...")
        self.update_pyproject_toml(new_version, dry_run=dry_run)
        self.update_init_py(new_version, dry_run=dry_run)
        
        if not dry_run:
            # Git operations
            print("📤 Committing and pushing changes...")
            self.commit_and_push(new_version, dry_run=dry_run)
            
            print("🏷️  Creating git tag...")
            self.create_git_tag(new_version, dry_run=dry_run)
            
            print(f"\n✅ Version bump complete! {current_version} → {new_version}")
            print(f"🏷️  Git tag created: v{new_version}")
            print("🚀 GitHub Actions will automatically publish to PyPI when the tag is pushed")
        else:
            print(f"\n✅ Dry run complete! Would bump {current_version} → {new_version}")


def main() -> None:
    """Main entry point for the version bump script."""
    parser = argparse.ArgumentParser(
        description="Bump version for the Dotloop project",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scripts/bump_version.py patch     # Bump patch version (1.0.0 → 1.0.1)
  python scripts/bump_version.py minor     # Bump minor version (1.0.0 → 1.1.0)
  python scripts/bump_version.py major     # Bump major version (1.0.0 → 2.0.0)
  python scripts/bump_version.py --current # Show current version
  python scripts/bump_version.py --dry-run patch  # Preview changes
        """
    )
    
    parser.add_argument(
        "bump_type",
        nargs="?",
        choices=["major", "minor", "patch"],
        help="Type of version bump to perform"
    )
    
    parser.add_argument(
        "--current",
        action="store_true",
        help="Show current version and exit"
    )
    
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without making them"
    )
    
    args = parser.parse_args()
    
    try:
        bumper = VersionBumper()
        
        if args.current:
            current_version = bumper.get_current_version()
            print(f"Current version: {current_version}")
            return
        
        if not args.bump_type:
            parser.error("bump_type is required unless --current is specified")
        
        bumper.bump(args.bump_type, dry_run=args.dry_run)
        
    except Exception as e:
        print(f"❌ Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main() 