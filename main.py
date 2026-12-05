from stats import word_counter, count_characters, chars_dict_to_sorted_list
import sys

# this extracts the file contents like txt and stores in a variable
def get_book_text(file_path: str) -> str: 
    with open(file_path) as f:
        file_content = f.read()
    return file_content



def main():   
    file_path = sys.argv[1]
    file_content = get_book_text(f"{file_path}")
    total_words = word_counter(file_content)

    print("====================== BOOKBOT ===========================")
    print(f"Analyzing book found at {file_path}")
    print("----------- Word Count ----------")
    print(f"Found {total_words} total words")
    print("--------- Character Count -------")
    

    character_frequency_dict: dict[str, int] = count_characters(file_content)

    character_frequency_list: list[tuple[str, int]] = chars_dict_to_sorted_list(character_frequency_dict)
    for key, value in character_frequency_list:
        if key.isalpha():
            print(f"{key}: {value}")

    print("============= END ===============")
    # print(file_content.upper())

# helps to avoid running code in main function while importing in another class
if __name__ == "__main__":
    main()
        