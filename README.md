# ibancheck

IBAN validator MCP server: checks country length, the mod-97 check digits and formatting of International Bank Account Numbers.

Experimental Model Context Protocol server for payment forms and data cleaning. It normalizes an IBAN, checks its length against the country table and verifies the ISO 13616 mod-97 checksum, and can compute check digits for a BBAN.

Status: experimental, a small learning project. Tool names and outputs may change.

## Tools

- `validate`: Validate an IBAN; returns ok plus the reason when it fails.
- `check_digits`: Compute the two IBAN check digits for a country code and BBAN.
- `normalize`: Upper-case and strip spaces and dashes.

## Run

```
uvx --from git+https://github.com/gomyx/ibancheck ibancheck
```

Client config (Claude Desktop, Cursor, or any MCP client that launches stdio servers):

```json
{"mcpServers": {"ibancheck": {"command": "uvx", "args": ["--from", "git+https://github.com/gomyx/ibancheck", "ibancheck"]}}}
```

## Develop

```
python tests/test_core.py
```

The core functions have no MCP dependency, so the tests run with the standard library only.

## License

MIT
