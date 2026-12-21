# Security

Use the Security tab for private reporting when enabled, or request a private channel from the maintainer. Include the affected commit, runtime and a minimal synthetic example. Remove credentials, customer data and logs with identifiers.

## Deployment boundaries

The tests demonstrate restartability in one connection. SQLite locking and concurrent writes can still interrupt a deployment. Retire legacy writers before switching reads.
