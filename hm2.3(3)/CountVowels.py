
def count_vowels(text: str):
    vowels = 0
    for letter in text:
        if letter in 'aeiouAEIOU':
            vowels += 1
    return vowels




