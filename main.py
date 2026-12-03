def get_book_text(file_path: str) -> str: 
    with open(file_path) as f:
        file_content = f.read()
    return file_content

def word_counter(file_content: str) -> int:
    words = file_content.split()
    return len(words)






def main():
    file_content = get_book_text("/home/hansith/projects/hansithe/BookBot/books/frankenstein.txt")
    total_words = word_counter(file_content)
    print(f"Found {total_words} total words")
    
if __name__ == "__main__":
    main()
        