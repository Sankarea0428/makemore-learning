"""Download Tiny Shakespeare once, keeping the original UTF-8 bytes."""
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.error import URLError
from urllib.request import urlopen

URL = "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt"
TARGET = Path(__file__).resolve().parents[1] / "data" / "tinyshakespeare.txt"


def main():
    if TARGET.is_file():
        print(f"Dataset already exists: {TARGET}")
        return
    temporary = None
    try:
        with urlopen(URL, timeout=30) as response:
            content = response.read()
        if not content.decode("utf-8").strip():
            raise ValueError("Empty dataset")
        TARGET.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=TARGET.parent, suffix=".part", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(content)
        temporary.replace(TARGET)
    except (OSError, URLError, ValueError) as exc:
        raise SystemExit(f"Download failed: {exc}\nRetry or save {URL} as {TARGET} (UTF-8).") from exc
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    print(f"Saved {TARGET}")


if __name__ == "__main__":
    main()
