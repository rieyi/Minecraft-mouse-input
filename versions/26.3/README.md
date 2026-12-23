# Mouse Input · Java 26.3

[Quick start](../../README.md#quick-start) · [Callbacks](../../README.md#callbacks) · [SHA-256 checksums](dist/SHA256SUMS.txt)

Hold left click while looking into the air. Use Adventure mode and hold the sample in your main hand.

| Install | Download | Destination |
| :--- | :--- | :--- |
| Required | [Core](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Core-26.3.zip) | World `datapacks/` |
| Choose one | [Light](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Adapter-Light-26.3.zip) or [Resin](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Adapter-Resin-26.3.zip) | World `datapacks/` |
| Optional feedback | [Example](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Example-26.3.zip) | World `datapacks/` |
| Match your adapter | [Light Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Resources-Light-26.3.zip) (optional) or [Resin Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/26.3/dist/MouseInput-Resources-Resin-26.3.zip) | Client `resourcepacks/` |

Run `/reload`, then `/function mouseinput_light:give` for Light or `/function mouseinput_resin:give` for Resin. The samples are already configured.

## Build

Data pack format `121.0` · Resource pack format `97.1`

From this directory in a full checkout, run `python3 test.py` to rebuild and validate the six ZIPs in [dist](dist/).

## License

[Mouse Input Noncommercial License 1.0](../../LICENSE)
