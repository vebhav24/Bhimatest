def is_palindrome(text: str) -> bool:
    """Return whether text reads the same forward and backward."""
    normalized = "".join(character.casefold() for character in text if character.isalnum())
    return normalized == normalized[::-1]


if __name__ == "__main__":
    phrase = input("Enter a word or phrase: ")
    if is_palindrome(phrase):
        print("It is a palindrome.")
    else:
        print("It is not a palindrome.")
