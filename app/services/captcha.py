import random


def generate_captcha() -> tuple[str, int]:
    left = random.randint(1, 20)
    right = random.randint(1, 20)

    question = f"{left} + {right}"
    answer = left + right

    return question, answer