import tkinter as tk
import random
import time

screen = tk.Tk()
screen.geometry("800x500")
screen.title("Typing Test")

para = ["The quick brown fox jumps over the lazy dog. This sentence is famous because it contains every letter of the English alphabet. Practicing with pangrams like this one helps improve your familiarity with the keyboard layout. As you type, focus on accuracy and speed, aiming to minimize errors while increasing your words per minute.",
        "On a sunny day at the beach, families gather to enjoy the warm sand and gentle waves. Children build sandcastles while adults relax under colorful umbrellas. The sound of laughter fills the air, and the scent of saltwater creates a refreshing atmosphere. As the sun begins to set, the sky transforms into a canvas of vibrant colors, making it a perfect end to a delightful day.",
        "In today's fast-paced world, technology plays a crucial role in our daily lives. From smartphones to artificial intelligence, innovations continue to reshape how we communicate, work, and learn. As we embrace these advancements, it is essential to consider their impact on society and the environment. By understanding both the benefits and challenges of technology, we can navigate the future with greater awareness and responsibility.",
        "Learning is a lifelong journey that takes us through various experiences and challenges. Each lesson, whether in a classroom or through personal experiences, contributes to our growth and understanding of the world. Embracing curiosity and a willingness to adapt allows us to develop new skills and perspectives. As we explore new ideas, we become more equipped to face the complexities of life."]

time_left = 60
timer_running = False
start_time = 0
selected_para = random.choice(para)
def timer():
        global time_left
        if time_left > 0:
                time_left -= 1
                timer_text.config(text=f"Time left: {time_left}")
                timer_text.after(1000, timer)
        else:
                text_entry.config(state='disabled')
                calculate_result()

def start_timer(event):
        global timer_running, start_time
        if not timer_running:
                timer_running = True
                start_time = time.time()
                timer()

def calculate_result():
        typed_text = text_entry.get()
        original_words = selected_para.split()
        typed_words = typed_text.split()

        # word per minute calculation
        elapsed_time = 60
        wpm = len(typed_words) * 60 // elapsed_time

        # accuracy checking
        correct_words = sum(1 for i, word in enumerate(typed_words) if i < len(original_words) and word == original_words[i])
        accuracy = (correct_words / len(original_words)) * 100

        result_label.config(text=f"WPM: {wpm} | Accuracy: {accuracy:.2f}%")


heading = tk.Label(screen, text="Typing__Speed__Test", font=("Georgia", 40))
heading.pack(anchor="center", pady=20)

timer_text = tk.Label(screen, text=time_left, font=("Georgia", 30), bg="black", fg="white")
timer_text.pack(anchor="center", pady=10)

desc_text = tk.Label(screen, text=selected_para, font=("Georgia", 15), wraplength=500)
desc_text.pack(anchor="center", pady=10, padx=10)

text_entry = tk.Entry(screen, font=("Georgia", 15), justify="center", width=30,)
text_entry.pack(anchor="center", pady=5, padx=10)
text_entry.bind("<Key>", start_timer)


result_label = tk.Label(screen, text="", font=("Georgia", 20), fg="green")
result_label.pack(anchor="center", pady=10)


screen.mainloop()