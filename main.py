# Homework: Compare unique words in 2 books by 2 different authors

punctuation = ",.;:!?\"'()[]{}-*<>_@#$%^&~/\\0123456789"

def count_unique_words(file_name):
    """
    Opens a text file, removes punctuation, splits into words,
    and uses a dictionary to count each word.
    Returns the dictionary of words and their counts.
    """
    fd = open(file_name, "r", encoding="utf-8")
    d = {}
    for line in fd:
        # Remove punctuation (same technique as in class)
        for c in punctuation:
            line = line.replace(c, " ")
        # Convert to lowercase so "The" and "the" count as the same word
        line = line.lower()
        # Split the line into words
        words = line.split()
        for word in words:
            if word in d:
                d[word] += 1
            else:
                d[word] = 1
    fd.close()
    return d


def show_results(author, file_name, word_dict):
    """
    Prints the results for one book.
    """
    total_words = 0
    for key in word_dict:
        total_words += word_dict[key]
    unique_words = len(word_dict)
    print("Author:", author)
    print("File:", file_name)
    print("Total words:", total_words)
    print("Unique words:", unique_words)
    print()


def most_common(word_dict, n=10):
    """
    Prints the n most common words from the dictionary.
    (Based on the common_words function from Session 11&12)
    """
    values = list(word_dict.values())
    values.sort(reverse=True)
    common = []
    seen = []
    for number in values:
        if len(common) >= n:
            break
        for key in word_dict:
            if word_dict[key] == number and key not in seen:
                common.append((key, number))
                seen.append(key)
                break
    print("Top", n, "most common words:")
    for i in common:
        print("  ", i[0], "-", i[1], "times")
    print()


# ===============================================================
# CHANGE THESE VALUES TO MATCH YOUR BOOKS
# ===============================================================
author1 = "Goethe"
file1 = "goethe.txt"         # <-- replace with your file name

author2 = "Fafka"
file2 = "kafka.txt"        # <-- replace with your file name
# ===============================================================

# Count unique words for each book
print("=" * 50)
print("UNIQUE WORDS COMPARISON")
print("=" * 50)
print()

dict1 = count_unique_words(file1)
show_results(author1, file1, dict1)
most_common(dict1)

dict2 = count_unique_words(file2)
show_results(author2, file2, dict2)
most_common(dict2)

# Compare the two authors
unique1 = len(dict1)
unique2 = len(dict2)

print("=" * 50)
print("CONCLUSION")
print("=" * 50)
if unique1 > unique2:
    print(author1, "used more unique words:", unique1, "vs", unique2)
elif unique2 > unique1:
    print(author2, "used more unique words:", unique2, "vs", unique1)
else:
    print("Both authors used the same number of unique words:", unique1)