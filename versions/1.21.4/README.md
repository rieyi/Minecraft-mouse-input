# Mouse Input · Java 1.21.4

[Quick start](../../README.md#quick-start) · [Callbacks](../../README.md#callbacks) · [SHA-256 checksums](dist/SHA256SUMS.txt)

Aim at short grass before holding left click. An empty swing does not start the timer on this version. Use Adventure mode and hold the sample in your main hand.

| Install | Download | Destination |
| :--- | :--- | :--- |
| Required | [Core](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Core-1.21.4.zip) | World `datapacks/` |
| Choose one | [Light](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Adapter-Light-1.21.4.zip) or [Resin](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Adapter-Resin-1.21.4.zip) | World `datapacks/` |
| Optional feedback | [Example](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Example-1.21.4.zip) | World `datapacks/` |
| Match your adapter | [Light Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Resources-Light-1.21.4.zip) (optional) or [Resin Resources](https://github.com/rieyi/Minecraft-mouse-input/raw/refs/heads/main/versions/1.21.4/dist/MouseInput-Resources-Resin-1.21.4.zip) | Client `resourcepacks/` |

Run `/reload`, then `/function mouseinput_light:give` for Light or `/function mouseinput_resin:give` for Resin. The samples are already configured.

## Build

Data pack format `61` · Resource pack format `46`

From this directory in a full checkout, run `python3 test.py` to rebuild and validate the six ZIPs in [dist](dist/).

## License

[Mouse Input Noncommercial License 1.0](../../LICENSE)
