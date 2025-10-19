# test-gh-final

AINA-structured Python project.

## Structure

- `atoms/` - Pure, reusable functions (atomic units of logic)
- `features/` - Vertical feature slices
- `dev_docs/` - AINA-managed documentation
- `scripts/` - Operational and utility scripts

## Getting Started

### Run Tests

```bash
# Using UV
uv run pytest

# Or with just
just test
```

### Validate AINA Structure

```bash
aina validate
```

### Create Documentation

```bash
# Create a new ticket
aina generate ticket --title "My first task"

# Create a plan
aina generate plan --quarter 2025-q1 --title "Q1 Goals"

# Create an ADR
aina generate decision --title "Use PostgreSQL"
```

## Development

### Code Quality

```bash
# Format code
just format

# Lint code
just lint

# Type check
just typecheck

# Run all checks
just check
```

### Testing

```bash
# Run all tests
just test

# Run with coverage
just test-cov

# Run fast tests only
just test-fast
```

## AINA Documentation

All documentation lives in `dev_docs/` and follows AINA conventions:

- **Tickets** (`dev_docs/tickets/`): Task tracking with velocity metrics
- **Plans** (`dev_docs/plans/`): Strategic planning documents
- **Decisions** (`dev_docs/decisions/`): Architecture Decision Records
- **Runbooks** (`dev_docs/runbooks/`): Operational procedures
- **Guides** (`dev_docs/guides/`): How-to documentation

## AINA Commands

```bash
# Check project health
aina doctor

# View development velocity
aina velocity

# Validate all documents
aina validate --strict
```

## License

MIT
