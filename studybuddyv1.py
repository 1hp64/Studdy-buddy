import string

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

   
    for word in keywords:
        if word in k:
            input
        
            question_key = keywords[word]
            
            return questions[question_key]

    return "sorry i dont know that"



