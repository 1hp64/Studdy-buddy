import string

import tkinter as tk
from tkinter import messagebox


questions = {
    "what is python": "Python is a high-level programming language.",
    "who created python": "Python was created by Guido van Rossum.",
    "what is a variable": "A variable is used to store data in a program.",
    "what is a list": "A list is a collection of ordered, changeable items in Python."
}

keywords = {
    "python": "what is python",
    "created": "who created python",
    "variable": "what is a variable",
    "list": "what is a list"
}



def normalise(text):
    text = text.lower().strip()
    mytable = str.maketrans("", "", string.punctuation)
    return text.translate(mytable)



def answer(user_input):
    k = normalise(user_input)
    if k in questions:
        return questions[k]
    for word in sorted(keywords, key=len, reverse=True):
        if word in k:
            question_key = keywords[word]
            final=questions.get(question_key)
            if final: 
              return final
    return "sorry i dont know that"




def on_ask():
    q = entry.get()
    if not q.strip():
        return
    if normalise(q) == "list":
        known = "\n".join(f"- {k}" for k in qa)
        messagebox.showinfo("Known questions", known)
        return
    resp = answer(q)
    output.config(state="normal")
    output.insert("end", f"You: {q}\nBot: {resp}\n\n")
    output.config(state="disabled")
    entry.delete(0, "end")









root = tk.Tk()
root.title("Study Buddy (v1.2)")

frame = tk.Frame(root, padx=12, pady=12)
frame.pack(fill="both", expand=True)

entry = tk.Entry(frame, width=100)
entry.pack(side="left", fill="y", expand=True)
entry.bind("<Return>", lambda e: on_ask())

btn = tk.Button(frame, text="Ask", command=on_ask)
btn.pack(side="left", padx=50)

output = tk.Text(root, width=150, height=16, state="disabled")
output.pack(padx=12, pady=(8, 12), fill="both", expand=True)

root.mainloop()


