# zero-downtime-migrations

Rehearse a resumable SQLite column backfill alongside legacy reads.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Create `items(id INTEGER PRIMARY KEY, label TEXT NOT NULL, title TEXT)` in a disposable SQLite database. Have new writers populate both names. Call `backfill(connection, 100)` until it returns zero. Compare reads, then switch to title. Keep label through the rollback window.

## Limitations

The tests demonstrate restartability in one connection. SQLite locking and concurrent writes can still interrupt a deployment. Retire legacy writers before switching reads.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
