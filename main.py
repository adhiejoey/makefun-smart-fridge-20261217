ENTRY = (
    "Family, this is the fridge: fourth visit at 2 AM and he still pretends "
    "the leftover rendang will be different this time. It won't. I checked."
)


def emit() -> None:
    print(ENTRY)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    assert len(ENTRY) == 141
    emit()
