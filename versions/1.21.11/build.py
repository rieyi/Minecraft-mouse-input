"""Build the versioned Mouse Input datapacks and resource packs."""
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
VERSION = ROOT.name
OUT = ROOT / "dist"
LICENSE = ROOT.parents[1] / "LICENSE"
PACKS = {
    "core": ROOT / "core",
    "adapter_resin": ROOT / "adapter-resin",
    "adapter_light": ROOT / "adapter-light",
    "resources_resin": ROOT / "resources-resin",
    "resources_light": ROOT / "resources-light",
    "example": ROOT / "example",
}
NAMES = {
    "core": f"MouseInput-Core-{VERSION}.zip",
    "adapter_resin": f"MouseInput-Adapter-Resin-{VERSION}.zip",
    "adapter_light": f"MouseInput-Adapter-Light-{VERSION}.zip",
    "resources_resin": f"MouseInput-Resources-Resin-{VERSION}.zip",
    "resources_light": f"MouseInput-Resources-Light-{VERSION}.zip",
    "example": f"MouseInput-Example-{VERSION}.zip",
}


def write_archive(source: Path, target: Path):
    files = sorted(path for path in source.rglob("*") if path.is_file() and not any(
        part.startswith(".") for part in path.relative_to(source).parts
    ))
    target.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(target, "w") as archive:
        archive.writestr(ZipInfo("LICENSE"), LICENSE.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=7)
        for path in files:
            if path.is_symlink() or path.suffix not in {".json", ".mcmeta", ".mcfunction", ".vsh", ".png"}:
                raise ValueError(f"unexpected pack file {path}")
            name = path.relative_to(source).as_posix()
            if name.startswith("/") or ".." in Path(name).parts:
                raise ValueError(f"unsafe archive member {name}")
            info = ZipInfo(name)
            info.compress_type = ZIP_DEFLATED
            archive.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=7)
    return {
        "file": target.name,
        "files": len(files) + 1,
        "bytes": target.stat().st_size,
        "sha256": sha256(target.read_bytes()).hexdigest(),
    }


def main():
    OUT.mkdir(exist_ok=True)
    report = {key: write_archive(PACKS[key], OUT / NAMES[key]) for key in PACKS}
    (OUT / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    (OUT / "SHA256SUMS.txt").write_text(
        "\n".join(f'{report[key]["sha256"]}  {report[key]["file"]}' for key in report) + "\n"
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
