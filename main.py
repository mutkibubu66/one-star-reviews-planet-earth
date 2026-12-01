"""One-Star Reviews of Planet Earth — entry program.

Writes a single one-line, one-star review of Planet Earth to
/output/entry.txt. Pure stdlib, deterministic, no network, no randomness,
no wall-clock.
"""

import os

REVIEW = (
    "One star. Lovely views, but the landlord flooded the basement, set "
    "the attic on fire, then raised the rent \u2014 and checkout is permanent."
)


def main():
    # Gate: the entry must be 1-159 characters of non-whitespace text.
    assert 1 <= len(REVIEW.strip()) <= 159, "review out of range: %d chars" % len(REVIEW)
    assert "\n" not in REVIEW, "review must be a single line"
    # The review must read as a review of the planet itself, not a stray joke.
    assert REVIEW.startswith("One star"), "review must open as a one-star review"
    assert "landlord" in REVIEW, "review must keep its landlord complaint"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")

    # Read-back verification: what the grader will see is exactly the review.
    with open(path, encoding="utf-8") as f:
        assert f.read().strip() == REVIEW, "read-back mismatch"


if __name__ == "__main__":
    main()
