import random

def play_game():
    print("🎯 Chào mừng đến với trò chơi ĐOÁN SỐ!")
    print("Tôi đang nghĩ một số từ 1 đến 100...")
    
    secret = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("👉 Nhập dự đoán của bạn: "))
            attempts += 1
        except ValueError:
            print("⚠️ Vui lòng nhập một số hợp lệ!")
            continue

        if guess < secret:
            print("🔼 Số của bạn nhỏ hơn!")
        elif guess > secret:
            print("🔽 Số của bạn lớn hơn!")
        else:
            print(f"🎉 Chính xác! Số là {secret}. Bạn đã đoán sau {attempts} lần.")
            break

if __name__ == "__main__":
    play_game()
