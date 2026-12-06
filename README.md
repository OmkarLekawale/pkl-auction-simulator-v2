# Logging

The application writes concise `INFO`-and-higher messages to the terminal and detailed `DEBUG`-and-higher messages to `logging/log.log`. The file is appended to across runs. Call `setup_config()` from each executable entry point; repeated calls do not add duplicate handlers.

Set the terminal and file thresholds independently:

```sh
AUCTION_SIM_CONSOLE_LOG_LEVEL=INFO AUCTION_SIM_FILE_LOG_LEVEL=DEBUG pkl-auction-simulator
```

- `AUCTION_SIM_CONSOLE_LOG_LEVEL=WARNING` makes the terminal quieter.
- `AUCTION_SIM_CONSOLE_LOG_LEVEL=DEBUG` shows detailed traces in the terminal too.
- `AUCTION_SIM_FILE_LOG_LEVEL=INFO` reduces detail saved in the file; leave it at `DEBUG` when investigating issues.

Defaults are `INFO` for the terminal and `DEBUG` for the file. `AUCTION_SIM_LOG_LEVEL` remains supported as an alias for the console threshold.
