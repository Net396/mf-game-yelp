"""Entry: a game character's one-line Yelp review of the player.

One concrete habit (respawning into the same fireball), then the
AFK abandonment in the poison swamp as the closing sting.
"""
import os

TEXT = (
    "★☆☆☆☆ He respawned into the same boss fireball eleven times, "
    "called it 'learning the pattern,' then left me AFK in a poison swamp through dinner."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 199, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
