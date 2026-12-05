import random


def main():
    answer = random.randint(1, 100)
    tries = 0
    print("猜數字遊戲：我諗咗一個 1 到 100 之間嘅數字，估下係幾多！")
    while True:
        try:
            guess = int(input("你估係："))
        except ValueError:
            print("請輸入數字。")
            continue
        tries += 1
        if guess < answer:
            print("細咗，再估大啲。")
        elif guess > answer:
            print("大咗，再估細啲。")
        else:
            print(f"啱晒！答案就係 {answer}，你估咗 {tries} 次。")
            break


if __name__ == "__main__":
    main()
