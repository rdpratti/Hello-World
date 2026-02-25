# word_letter_counter.py
# Reads a text file and counts words and letters

import sys
import os
from collections import Counter

def count_words_and_letters(filepath):
    """
    Read a text file and count words and letters.
    
    Args:
        filepath: Path to the text file
    
    Returns:
        dict containing word count, letter count, and letter frequency
    """
    
    if not os.path.exists(filepath):
        print(f"Error: File not found: {filepath}")
        sys.exit(1)
    
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Word count
    words = text.split()
    word_count = len(words)
    
    # Letter count (alphabetic characters only)
    letters = [c.lower() for c in text if c.isalpha()]
    letter_count = len(letters)
    
    # Letter frequency
    letter_freq = Counter(letters)
    
    return {
        'word_count': word_count,
        'letter_count': letter_count,
        'letter_frequency': letter_freq
    }

def display_results(filepath, results):
    """Display the results in a readable format."""
    
    print(f"\n{'='*50}")
    print(f"File: {filepath}")
    print(f"{'='*50}")
    print(f"Total Words:   {results['word_count']:,}")
    print(f"Total Letters: {results['letter_count']:,}")
    print(f"\nLetter Frequency (top 10):")
    print(f"{'-'*30}")
    
    for letter, count in results['letter_frequency'].most_common(10):
        bar = '=' * (count * 20 // results['letter_count'])
        print(f"  {letter}: {count:>6,}  {bar}")
    
    print(f"{'='*50}\n")

def main():
    
    if len(sys.argv) < 2:
        print("Usage: python word_letter_counter.py <filepath>")
        print("Example: python word_letter_counter.py myfile.txt")
        sys.exit(1)
    
    filepath = sys.argv[1]
    results = count_words_and_letters(filepath)
    display_results(filepath, results)

if __name__ == '__main__':
    main()
