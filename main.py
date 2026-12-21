"""Write one dad text reply to /output/entry.txt (make.fun Text From Dad)."""
import os

LINE = 'Proud of you. Zoomed in on the photo: great achievement, terrible posture. Shoulders back, kiddo. You earned it.'


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert LINE.count(".") >= 2, "dad texts ramble in short bursts"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
