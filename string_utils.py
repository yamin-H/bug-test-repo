def reverse_string(s):
    return s[::-1]

def is_palindrome(s):
    return s == s[::-1]

def count_vowels(s):
    vowels = "aeiou"
    count = 0
    for char in s.lower():
        if char in vowels:
            count += 1
    return count

def capitalize_words(s):
    words = s.split(" ")
    result = []
    for word in words:
        result.append(word[0].upper() + word[1:])
    return " ".join(result)

def truncate(s, max_length):
    if len(s) > max_length:
        return s[:max_length] + "..."
    return s

print("wor is done")
