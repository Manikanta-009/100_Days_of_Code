"""
Sample input:
twisted_palindrome('Racecar')
twisted_palindrome('Jersey7')
twisted_palindrome('Anna')

Sample output:
'racecar' is a twisted palindrome
'jersey7' is invalid input, please provide characters only
'anna' is a twisted palindrome
"""

def twisted_palindrome(word):
    # Convert the word to lowercase and remove spaces
    word = word.lower().replace(" ", "")
    
    # Check for valid input
    if not word.isalpha():
        return f"'{word}' is invalid input, please provide characters only"
    
    # Create a sequence representing positions in the English alphabet (a=1, b=2, ..., z=26)
    sequence = [ord(character) - ord('a') + 1 for character in word]
    
    left_character = 0
    right_character = len(word) - 1
    
    while left_character < right_character:
        if sequence[left_character] != sequence[right_character]:
            return f"'{word}' is not a twisted palindrome"
        
        left_character += 1
        right_character -= 1
    
    return f"'{word}' is a twisted palindrome"

if __name__ == "__main__":
    print(twisted_palindrome('Racecar'))  # 'racecar' is a twisted palindrome
    print(twisted_palindrome('Jersey7'))  # 'jersey7' is invalid input, please provide characters only
    print(twisted_palindrome('Anna'))     # 'anna' is a twisted palindrome
