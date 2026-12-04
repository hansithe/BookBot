from stats import word_counter, count_characters, chars_dict_to_sorted_list

# this extracts the file contents like txt and stores in a variable
def get_book_text(file_path: str) -> str: 
    with open(file_path) as f:
        file_content = f.read()
    return file_content








def main():
    file_content = get_book_text("/home/hansith/projects/hansithe/BookBot/books/frankenstein.txt")
    total_words = word_counter(file_content)
    print(f"Found {total_words} total words")

    character_frequency_dict: dict[str, int] = count_characters(file_content)

    character_frequency_list: list[tuple[str, int]] = chars_dict_to_sorted_list(character_frequency_dict)
    for key, value in character_frequency_list:
        print(f"{key}: {value}")


    # print(file_content.upper())

# helps to avoid running code in main function while importing in another class
if __name__ == "__main__":
    main()
        