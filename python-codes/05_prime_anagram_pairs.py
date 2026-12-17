"""
Sample input:
start = 2
end = 100

Sample output:
Prime Anagram Pairs Solution
----------------------------------------
Finding prime anagram pairs between 2 and 100:

Prime Anagram Pairs:
Prime Anagram Pair: (13, 31)
Prime Anagram Pair: (17, 71)
Prime Anagram Pair: (37, 73)
Prime Anagram Pair: (79, 97)
"""

def is_prime(number):
    if number < 2:
        return False
    for divisor in range(2, int(number**0.5)+1):
        if number % divisor == 0:
            return False
    return True

def sorted_anagram_representation(number):
    return ''.join(sorted(str(number)))

def find_prime_anagram(start, end):
    prime_numbers = [number for number in range(start, end) if is_prime(number)]
    anagram_dict = dict()
    for prime in prime_numbers:
        anagram = sorted_anagram_representation(prime)
        if anagram in anagram_dict:
            anagram_dict[anagram].append(prime)
        else:
            anagram_dict[anagram] = [prime]

    anagram_pairs_result = [tuple(pair) for pair in anagram_dict.values() if len(pair) >= 2]
    result = ''
    for pair in anagram_pairs_result: 
        result += f"Prime Anagram Pair: {pair}\n"

    return result


if __name__ == '__main__':
    print("Prime Anagram Pairs Solution")
    print("-" * 40)

    start, end = 2, 100

    print(f"Finding prime anagram pairs between {start} and {end}:\n")
    prime_anagrams = find_prime_anagram(start, end)

    if prime_anagrams:
        print("Prime Anagram Pairs:\n" + prime_anagrams)
    else:
        print("No prime anagram pairs found in the given range.")
