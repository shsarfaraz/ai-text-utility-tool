from utils import clean_text, word_count, change_case

def main():
    print("=== AI Text Utility Tool ===")

    text = input("Enter your text: ")

    print("\n--- Cleaned Text ---")
    print(clean_text(text))

    print("\n--- Word Count ---")
    print(word_count(text))

    print("\n--- Uppercase ---")
    print(change_case(text, "upper"))

    print("\n--- Lowercase ---")
    print(change_case(text, "lower"))


if __name__ == "__main__":
    main()