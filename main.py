"""Funniest Loading Screen Tip for Real Life Wins."""

TIP = (
    "Tip: Sleep is your only save point. Never start the Monday "
    "boss fight on 12% battery with no snacks in your inventory."
)


def main() -> None:
    print(TIP)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TIP + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
