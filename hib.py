#!/usr/bin/env python3
"""
HIB - Word Frequency System
Counts the frequency of specified words in files or stdin.
"""

import argparse
import sys
import re
from pathlib import Path
from typing import List, Dict
from collections import defaultdict


def load_word_list(word_file: Path) -> List[str]:
    """Load words and phrases from the word list file."""
    try:
        with open(word_file, 'r', encoding='utf-8') as f:
            words = [line.strip() for line in f if line.strip()]
        return words
    except FileNotFoundError:
        print(f"Error: Word list file '{word_file}' not found.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error reading word list file: {e}", file=sys.stderr)
        sys.exit(1)


def count_words_in_text(text: str, word_list: List[str]) -> Dict[str, int]:
    """Count occurrences of words and phrases from word_list in the given text."""
    word_counts = defaultdict(int)
    text_lower = text.lower()
    
    for item in word_list:
        item_lower = item.lower()
        # Use word boundaries to match whole words/phrases
        # Replace spaces with \s+ to handle multiple spaces/newlines
        pattern = r'\b' + re.escape(item_lower).replace(r'\ ', r'\s+') + r'\b'
        matches = re.findall(pattern, text_lower)
        count = len(matches)
        if count > 0:
            word_counts[item_lower] = count
    
    return word_counts


def process_file(file_path: Path, word_list: List[str]) -> Dict[str, int]:
    """Process a single file and return word counts."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
        return count_words_in_text(text, word_list)
    except Exception as e:
        print(f"Warning: Could not read file '{file_path}': {e}", file=sys.stderr)
        return {}


def process_stdin(word_list: List[str]) -> Dict[str, int]:
    """Process stdin and return word counts."""
    text = sys.stdin.read()
    return count_words_in_text(text, word_list)


def write_results(results: List[tuple], output_file, include_csv_header: bool):
    """Write results to output file or stdout."""
    if include_csv_header:
        output_file.write("filename,word,count\n")
    
    for filename, word, count in results:
        output_file.write(f"{filename},{word},{count}\n")


def main():
    parser = argparse.ArgumentParser(
        description='HIB - Word Frequency System: Count word frequencies in files or stdin'
    )
    
    parser.add_argument(
        '-w', '--words',
        required=True,
        type=Path,
        help='File containing list of words to search for (one per line)'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=Path,
        help='Output file (default: stdout)'
    )
    
    parser.add_argument(
        '-c', '--csv',
        action='store_true',
        help='Include CSV headers in output'
    )
    
    parser.add_argument(
        'files',
        nargs='*',
        type=Path,
        help='Files to process (if none provided, reads from stdin)'
    )
    
    args = parser.parse_args()
    
    # Load word list
    word_list = load_word_list(args.words)
    
    if not word_list:
        print("Warning: Word list is empty.", file=sys.stderr)
    
    # Process files or stdin
    results = []
    
    if args.files:
        # Process each file
        for file_path in args.files:
            if not file_path.exists():
                print(f"Warning: File '{file_path}' not found, skipping.", file=sys.stderr)
                continue
            
            word_counts = process_file(file_path, word_list)
            
            for word in sorted(word_list, key=str.lower):
                count = word_counts.get(word.lower(), 0)
                if count > 0:
                    results.append((str(file_path), word, count))
    else:
        # Process stdin
        word_counts = process_stdin(word_list)
        
        for word in sorted(word_list, key=str.lower):
            count = word_counts.get(word.lower(), 0)
            if count > 0:
                results.append(("stdin", word, count))
    
    # Write results
    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as output_file:
                write_results(results, output_file, args.csv)
        except Exception as e:
            print(f"Error writing to output file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        write_results(results, sys.stdout, args.csv)


if __name__ == '__main__':
    main()

