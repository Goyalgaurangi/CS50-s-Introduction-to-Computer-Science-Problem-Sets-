
import math

# Function declarations are not needed in Python

# Get text from user
text = input("Text: ")


# Count number of letters
def count_letters(text):
    count = 0

    for char in text:
        if char.isalpha():
            count += 1

    return count


# Count number of words
def count_words(text):
    # Number of words = number of spaces + 1
    count = 1

    for char in text:
        if char == ' ':
            count += 1

    return count


# Count number of sentences
def count_sentences(text):
    count = 0

    for char in text:
        if char == '.' or char == '!' or char == '?':
            count += 1

    return count


# Call all three functions
letters = count_letters(text)
words = count_words(text)
sentences = count_sentences(text)


# Calculate Coleman-Liau index
L = (letters / words) * 100
S = (sentences / words) * 100

index = 0.0588 * L - 0.296 * S - 15.8

# Round the index to nearest integer
grade = math.floor(index + 0.5) if index >= 0 else math.ceil(index - 0.5)


# Print reading grade
if grade < 1:
    print("Before Grade 1")

elif grade >= 16:
    print("Grade 16+")

else:
    print(f"Grade {grade}")
