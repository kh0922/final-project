import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import json
import pyttsx3
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import matplotlib as mpl
import os

# 한글 폰트 설정 (Windows)
font_path = "C:/Windows/Fonts/malgun.ttf"
font_name = fm.FontProperties(fname=font_path).get_name()
mpl.rc('font', family=font_name)

# 마이너스 기호 깨짐 방지
mpl.rcParams['axes.unicode_minus'] = False

# ---------------- 음성 엔진 ----------------
engine = pyttsx3.init()

def speak(text):
    try:
        engine.say(text)
        engine.runAndWait()
    except:
        messagebox.showwarning("음성 오류", text)

# ---------------- 데이터 로드 ----------------
def load_questions():
    try:
        with open("questions.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        messagebox.showerror("오류", "questions.json not found")
        return []
    except:
        messagebox.showerror("오류", "문제 데이터를 불러올 수 없음")
        return []

questions = load_questions()
index = 0
correct = 0
attempts = 0

# ---------------- GUI ----------------
root = tk.Tk()
root.title("📚 플래시카드 학습 프로그램")
root.geometry("400x500")

# ---------------- 카드 이미지 ----------------
try:
    img = Image.open("card.png")
    img = img.resize((300, 180))
    card_img = ImageTk.PhotoImage(img)
    img_label = tk.Label(root, image=card_img)
    img_label.pack(pady=10)
except:
    img_label = tk.Label(root, text="📘 FLASH CARD 📘", font=("맑은 고딕", 16))
    img_label.pack(pady=10)

question_label = tk.Label(root, text="", font=("맑은 고딕", 14), wraplength=350)
question_label.pack(pady=10)

answer_entry = tk.Entry(root, font=("맑은 고딕", 14))
answer_entry.pack(pady=10)

# ---------------- 기능 ----------------
def show_question():
    if index < len(questions):
        question_label.config(text=questions[index]["question"])
        answer_entry.delete(0, tk.END)
    else:
        messagebox.showinfo("완료", "모든 문제 완료!")
        speak("학습이 완료되었습니다!")

def next_question():
    global index, correct, attempts

    if index >= len(questions):
        return

    user = answer_entry.get().strip().lower()
    real = questions[index]["answer"].lower()
    attempts += 1

    if user == real:
        correct += 1
        messagebox.showinfo("결과", "정답입니다!")
        speak("정답입니다!")
    else:
        messagebox.showinfo("결과", f"오답입니다!\n정답: {real}")
        speak(f"오답입니다. 정답은 {real}입니다")

    index += 1

    if index == len(questions):
        messagebox.showinfo(
            "학습 완료",
            f"모든 문제를 완료했습니다!\n\n"
            f"정답: {correct}개\n"
            f"오답: {attempts - correct}개"
        )
        speak("모든 문제를 완료했습니다")
        show_stats() 
        return

    show_question()

def show_stats():
    rate = (correct / attempts) * 100
    labels = ["정답", "오답"]
    values = [correct, attempts - correct]

    plt.bar(labels, values)
    plt.title(f"학습 통계 (정답률: {rate:.1f}%)")

    plt.xlabel("결과 구분")     
    plt.ylabel("문제 개수")    

    plt.show()

# ---------------- 버튼 ----------------
tk.Button(root, text="다음 문제", command=next_question).pack(pady=5)

show_question()
root.mainloop()
