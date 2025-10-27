import tkinter as tk
import random
from tkinter import messagebox

emotion_words = {
    "happy": ["joy", "smile", "laugh", "fun", "celebrate", "excited"],
    "sad": ["cry", "alone", "tears", "pain", "loss", "broken"],
    "angry": ["rage", "fight", "mad", "furious", "shout", "annoyed"],
    "surprised": ["shock", "wow", "unexpected", "amazed", "sudden"],
    "fear": ["scared", "horror", "ghost", "afraid", "danger"]
}

score = 0
rounds = 5
current_emotion = None

root = tk.Tk()
root.title("Emotion Typing Challenge")
root.geometry("500x400")
root.config(bg="#F3F3F3")

title = tk.Label(root, text="Emotion Typing Challenge", font=("Arial", 18, "bold"), bg="#F3F3F3")
title.pack(pady=10)

emotion_label = tk.Label(root, text="", font=("Helvetica", 24, "bold"), fg="#007ACC", bg="#F3F3F3")
emotion_label.pack(pady=30)

entry = tk.Entry(root, font=("Arial", 16), justify="center")
entry.pack(pady=10)

feedback = tk.Label(root, text="", font=("Arial", 14), bg="#F3F3F3")
feedback.pack(pady=10)

score_label = tk.Label(root, text=f"Score: {score}", font=("Arial", 14, "bold"), bg="#F3F3F3")
score_label.pack(pady=10)

def next_round():
    global current_emotion
    entry.delete(0, tk.END)
    feedback.config(text="")
    current_emotion = random.choice(list(emotion_words.keys()))
    emotion_label.config(text=current_emotion.upper())

def check_word(event=None):
    global score, rounds
    user_word = entry.get().lower().strip()
    if not user_word:
        return
    
    if user_word in emotion_words[current_emotion]:
        feedback.config(text="✅ Correct!", fg="green")
        score += 1
    else:
        feedback.config(text=f"❌ Wrong! ({current_emotion} words like {emotion_words[current_emotion][0]})", fg="red")
    
    score_label.config(text=f"Score: {score}")
    rounds -= 1

    if rounds > 0:
        root.after(1000, next_round)
    else:
        messagebox.showinfo("Game Over", f"Final Score: {score}/5")
        root.destroy()

start_btn = tk.Button(root, text="Start Game", font=("Arial", 14, "bold"), bg="#007ACC", fg="white", command=next_round)
start_btn.pack(pady=20)

entry.bind("<Return>", check_word)

root.mainloop()
