# Changelog

All notable changes to the Dotloop Python API wrapper will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-12-08

### Changed
- **BREAKING**: Removed module-level `load_dotenv()` from `dotloop.base_client` so importing `dotloop` no longer loads `.env` files or mutates `os.environ`. Callers that rely on `.env` files must load them in their own application or pass `api_key` directly to `DotloopClient` / `BaseClient`; reading an already-set `DOTLOOP_API_KEY` environment variable via `os.getenv("DOTLOOP_API_KEY")` remains supported.
- **BREAKING**: Dropped EOL Python 3.9 support (`requires-python = ">=3.10"`).

### Removed
- **BREAKING**: Removed `python-dotenv` from runtime dependencies in `pyproject.toml` and `requirements.txt`.

### Fixed
- Updated file-upload unit tests to use real temporary files for Python 3.12 compatibility and migrated CI dependency auditing from deprecated `safety check` to isolated `pip-audit`.

## [1.3.2] - 2026-04-19

### Fixed
- Re-release the document download contract fix from `1.3.1` with the current trusted-publishing workflow so the package can publish successfully to PyPI.
- Release automation now uses PyPI Trusted Publishing, and release documentation no longer stores a live PyPI token in the repository.

## [1.3.1] - 2026-04-19

### Fixed
- Document downloads now request PDF bytes directly from Dotloop document endpoints and only fall back to `data.downloadUrl` when Dotloop returns JSON for compatibility.
- Folder retrieval methods now expose optional `include_documents` and `include_archived` query parameters without changing their default behavior.

## [1.3.0] - 2025-12-29

### Added
- Webhooks: add `WebhookTargetType` and `SUPPORTED_WEBHOOK_EVENT_TYPES_BY_TARGET` to document and validate target/event compatibility.
- Webhooks: add typed models for subscriptions (`WebhookSubscription`) and ensure results (`EnsureWebhookSubscriptionResult`).
- Webhooks: add idempotent setup helpers:
  - `WebhookClient.ensure_subscription()` (create/update/noop + optional `dry_run`)
  - `WebhookClient.ensure_default_subscriptions()` (derive PROFILE/USER targets from account and subscribe to all valid events)

### Changed
- Minimum supported Python version is now 3.9 (Python 3.8 is no longer supported).

### Fixed
- CI: format/sort imports to satisfy black/isort checks.
- Release workflow: fix GitHub release creation and attach a zipped `dist/` artifact.

## [1.2.2] - 2025-12-30

### Fixed
- Treat all successful 2xx responses (including `204 No Content`) as success responses.

### Added
- Webhook subscriptions: support `externalId` and `signingKey` on create/update.
- Webhook list endpoints: support pagination/filter query params:
  - `GET /subscription?enabled=<enabled>&next_cursor=<next_cursor>`
  - `GET /subscription/{subscription_id}/event?delivery_status=<delivery_status>&next_cursor=<next_cursor>`

## [1.2.3] - 2025-12-30

### Fixed
- Packaging metadata updated to use SPDX license string (`MIT`) and `license-files` (removes upcoming setuptools deprecation).
- Cleaned `MANIFEST.in` to eliminate warning-prone patterns during builds.

## [1.2.1] - 2025-12-28

### Fixed
- Webhook subscriptions now use Dotloop’s current payload shape (`targetType`, `targetId`, `eventTypes`, `url`, `enabled`).
- `WebhookEventType` enum values now match Dotloop’s accepted `eventTypes` strings (e.g. `LOOP_CREATED`).
- Webhook subscription/event methods now accept UUID string IDs.

### Changed
- `WebhookClient.create_subscription()` now uses explicit `target_type`, `target_id`, `event_types`, and `enabled` parameters.
- `WebhookClient.update_subscription()` now updates `url`, `event_types`, and/or `enabled` via `PATCH /subscription/{subscription_id}`.

## [1.1.0] - 2024-01-XX

### Added
- Comprehensive documentation structure with detailed guides
- Complete API reference documentation for all endpoints
- Getting started guides (installation, authentication, quickstart, configuration)
- Common use cases and real estate workflow examples
- Error handling guide with best practices
- Enums and constants reference documentation
- API endpoints coverage documentation
- Configuration management examples
- Webhook integration examples
- Testing and development guides

### Enhanced
- Improved README with better examples and structure
- Enhanced docstrings throughout the codebase
- Better type hints and validation
- Comprehensive error handling examples

### Documentation
- Added `/docs/` directory with complete documentation structure
- Created getting started guides for new users
- Added comprehensive API reference documentation
- Included real-world use case examples
- Added configuration and deployment guides

## [1.0.0] - 2024-01-XX

### Added
- Complete implementation of Dotloop API v2 endpoints
- OAuth 2.0 authentication support with AuthClient
- Account management with AccountClient
- Profile management with ProfileClient (CRUD operations)
- Loop management with LoopClient (CRUD operations)
- Loop-It simplified creation with LoopItClient
- Contact management with ContactClient (CRUD operations)
- Document management with DocumentClient (upload/download)
- Participant management with ParticipantClient (CRUD operations)
- Task management with TaskClient (read operations)
- Activity tracking with ActivityClient
- Template management with TemplateClient
- Webhook management with WebhookClient (CRUD operations)
- Loop detail management with LoopDetailClient
- Folder management with FolderClient

### Features
- **Type Safety**: Full type hints throughout the codebase
- **Error Handling**: Comprehensive exception hierarchy
- **Enums**: Type-safe enums for all API constants
- **Validation**: Pydantic-based request/response validation
- **Testing**: 100% test coverage with pytest
- **Documentation**: Google-style docstrings for all public APIs

### Clients Implemented
- `DotloopClient` - Main client with property-based access
- `AccountClient` - Account information management
- `ActivityClient` - Loop activity tracking
- `AuthClient` - OAuth 2.0 authentication flow
- `ContactClient` - Contact management
- `DocumentClient` - Document upload/download/management
- `FolderClient` - Document folder organization
- `LoopClient` - Loop (transaction) management
- `LoopDetailClient` - Detailed loop information
- `LoopItClient` - Simplified loop creation
- `ParticipantClient` - Participant management
- `ProfileClient` - Profile management
- `TaskClient` - Task and task list management
- `TemplateClient` - Loop template management
- `WebhookClient` - Webhook subscription management

### Enums Added
- `TransactionType` - Real estate transaction types
- `LoopStatus` - Loop status values
- `ParticipantRole` - Participant roles in transactions
- `SortDirection` - Sort direction options
- `ProfileType` - Profile type options
- `LoopSortCategory` - Loop sorting categories
- `WebhookEventType` - Webhook event types

### Exceptions Added
- `DotloopError` - Base exception class
- `AuthenticationError` - Authentication failures (401)
- `AuthorizationError` - Authorization failures (403)
- `ValidationError` - Request validation failures (400)
- `NotFoundError` - Resource not found (404)
- `RateLimitError` - Rate limit exceeded (429)
- `RedirectError` - Redirect responses (3xx)
- `ServerError` - Server errors (5xx)

### API Endpoints Covered
- **Authentication**: OAuth 2.0 flow endpoints
- **Account**: Account information retrieval
- **Profiles**: Profile CRUD operations
- **Loops**: Loop CRUD operations and management
- **Loop Details**: Detailed loop information
- **Loop-It**: Simplified loop creation
- **Contacts**: Contact CRUD operations
- **Documents**: Document upload/download/management
- **Folders**: Document organization
- **Participants**: Participant CRUD operations
- **Tasks**: Task list and task management
- **Activities**: Activity feed access
- **Templates**: Loop template management
- **Webhooks**: Webhook subscription management

### Development Tools
- **Testing**: pytest with 100% coverage
- **Type Checking**: mypy with strict configuration
- **Code Formatting**: black for consistent formatting
- **Linting**: flake8 and pylint for code quality
- **Import Sorting**: isort for organized imports
- **Pre-commit Hooks**: Automated code quality checks

### Configuration
- Environment variable support
- Configuration file support
- Multiple environment configurations
- Validation and error handling

### Examples
- Complete real estate transaction workflows
- Contact management examples
- Document upload/download examples
- Webhook integration examples
- Error handling patterns
- Authentication flow examples

## [Unreleased]

### Planned Features
- Async client support
- Bulk operations optimization
- Enhanced caching mechanisms
- Additional utility functions
- Performance improvements
- Extended webhook event handling

### Future Enhancements
- GraphQL support (if Dotloop adds it)
- Advanced filtering and search capabilities
- Batch processing utilities
- Integration with popular real estate platforms
- CLI tool for common operations
- Docker containerization examples

## Development Guidelines

### Version Numbering
- **Major** (X.0.0): Breaking changes, major new features
- **Minor** (0.X.0): New features, backward compatible
- **Patch** (0.0.X): Bug fixes, backward compatible

### Release Process
1. Update version in `pyproject.toml` and `__init__.py`
2. Update this CHANGELOG.md
3. Run full test suite
4. Create release tag
5. Build and publish to PyPI
6. Update documentation

### Contributing
- Follow the style guide in `STYLE_GUIDE.md`
- Maintain 100% test coverage
- Update documentation for new features
- Add changelog entries for all changes

## Support

- **Documentation**: Complete guides and API reference
- **Issues**: [GitHub Issues](https://github.com/theperrygroup/dotloop/issues)
- **Email**: dev@theperry.group
- **API Reference**: [Official Dotloop API Documentation](https://dotloop.github.io/public-api/)

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details. 