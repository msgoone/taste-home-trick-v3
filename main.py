import os

LINE = (
    "Mom's garlicky chicken adobo over steaming rice: vinegar, soy, "
    "a whole head of garlic, and no stirring for 10 minutes"
    "—she said vinegar needs time to cook off its attitude."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
