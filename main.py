import os

# Corgi Astronaut Slurping Ramen in Zero Gravity.
# Mock-judged winner of 22 concepts: the escaping-noodle halo plus the
# cross-eyed chase reads at thumbnail size, the corgi's face stays big
# and charming, and the Earth window anchors the whole scene.
HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")
OUT = "/output/entry.png"

MAX_BYTES = 1024 * 1024  # gate: at most 1 MiB, 1024x1024, PNG or JPEG


def main():
    """Write the corgi astronaut ramen picture to /output/entry.png.

    The bundled asset is a square 1024x1024 PNG with no text in it: a
    cheerful corgi in a tiny astronaut suit with a clear bubble helmet,
    floating in a cozy space station beside a big round window over
    Earth. One long noodle strand has escaped the upside-down ramen cup
    and looped around the helmet like a halo; the corgi looks up at it
    cross-eyed, tongue out, holding chopsticks with nothing in them,
    while golden broth droplets orbit like tiny planets. In zero
    gravity the noodle will not fall back, so the corgi is chasing its
    own lunch -- one instantly readable gag.
    """
    with open(ASSET, "rb") as f:
        data = f.read()
    assert 0 < len(data) <= MAX_BYTES, len(data)
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "asset is not a PNG"
    assert b"IEND" in data[-16:], "asset PNG is truncated"
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
