import random

CHOICES = {"앞", "뒤"}


def play_coin_game() -> None:
    print("동전 앞/뒤 맞추기 게임입니다!")

    while True:
        guess = input("앞 또는 뒤를 입력하세요 (종료: q): ").strip()

        if guess.lower() == "q":
            print("게임을 종료합니다.")
            break

        if guess not in CHOICES:
            print("잘못된 입력입니다. '앞' 또는 '뒤'만 입력해주세요.")
            continue

        result = random.choice(["앞", "뒤"])
        print(f"동전 결과: {result}")

        if guess == result:
            print("정답입니다! 🎉")
        else:
            print("아쉽네요. 다음에 다시 도전하세요!")


if __name__ == "__main__":
    play_coin_game()
