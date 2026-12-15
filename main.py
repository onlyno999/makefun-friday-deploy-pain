"""One Line, Real Pain: deploying on a Friday (<=140 chars)."""
import os

# The pain in one image: your weekend now belongs to prod.
LINE = (
    "A Friday deploy isn't brave, it's just booking your whole "
    "weekend with the production database."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
