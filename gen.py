import random
# ---- Sample Text----
data = """
Hii how are you
Hello What are you doing
I am a College Student
what is your good name
Hope you are doing well
Pyhton makes coding easy
How was your day today
I am excited to learn new concepts
Nice to meet you
"""

# ---- Split text into words ----
words = data.lower().split()

bg = {}   # name for bigram dictionary

# Har word ko ek ek karke check kr rahe hain
for i in range(len(words) - 1):
    current_word = words[i]
    next_word = words[i + 1]

    # Check if word already exists
    if current_word not in bg:
        bg[current_word] = []   # create empty list

    # add next word
    bg[current_word].append(next_word)

#--prediction
import random

def next_word_suggest(text):
    w = text.lower().split()
    if len(w) == 0:
        return "Type Anything..."

    last = w[-1]

    if last in bg:
        lst = bg[last]
        i = random.randint(0, len(lst) - 1)
        return lst[i]

    return "No suggestion"


# --- User Interact ---
print("# created for practice")

while True:
    text = input("\n Enter text : ")

    # manual exit check
    if text == "exit" or text == "EXIT" or text == "Exit":
        print("Program ended.")
        break

    result = next_word_suggest(text)
    print("Suggest next word:", result)


