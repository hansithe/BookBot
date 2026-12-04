
from collections import Counter

# splits words in the sentence and stores in a list
def word_counter(file_content: str) -> int:
    words = file_content.split()
    return len(words)

# converts the characters in text as keys and counting frequency as value and stores in dict[key, val]
def count_characters(file_content: str) -> dict[str, int]:
    file_content = file_content.lower()
    character_frequency = dict(Counter(file_content)) # this automatically creates dict and adds letters (key) and frequency count (value)

    return character_frequency

# ex: ex = (a, 35) this function returns 35 which is in ex[1]
def sort_on(character_frequency_list: tuple[str, int]) -> int:
    return character_frequency_list[1]

# converts dict elementss in [(a: 34), (b: 78), (c: 90)] 
def chars_dict_to_sorted_list(character_frequency: dict[str, int]) -> list[tuple[str, int]]:
    character_frequency_list = list(character_frequency.items())

    # sortes the list [(a: 34), (b: 78), (c: 90)] ---> [("c", 90), ("b", 78), ("a", 34)]
    sorted_character_frequency_list = sorted(character_frequency_list, reverse=True, key=sort_on)
    return sorted_character_frequency_list

    


