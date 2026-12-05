import random
import string


def generate(length=16):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(random.choice(chars) for _ in range(length))


if __name__ == "__main__":
    raw = input("密碼長度（直接 Enter 用 16）：").strip()
    length = int(raw) if raw else 16
    print("你的隨機密碼：", generate(length))
