def capitalize_words(sentence: str) -> str:
    if not sentence:
        return ""
    return " ".join(word.capitalize() for word in sentence.split())


if __name__ == "__main__":
    example = "hello world"
    print(capitalize_words(example))
