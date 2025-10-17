# HIB - Word Frequency System

A Python program that counts the frequency of specified words in files or stdin.

## Features

- Read a word list from a file
- Process multiple files or stdin
- Output word frequencies in CSV format
- Optional CSV headers

## Usage

### Basic Usage

Count word frequencies in a file:

```bash
python hib.py -w words.txt file.txt
```

### Process Multiple Files

```bash
python hib.py -w words.txt file1.txt file2.txt file3.txt
```

### Read from stdin

```bash
cat file.txt | python hib.py -w words.txt
```

### Output to File

```bash
python hib.py -w words.txt -o results.csv file.txt
```

### Include CSV Headers

```bash
python hib.py -w words.txt -c file.txt
```

### Complete Example with All Options

```bash
python hib.py -w words.txt -o output.csv -c file1.txt file2.txt
```

## Command-Line Options

- `-w, --words` (required): File containing list of words to search for (one per line)
- `-o, --output`: Output file (default: stdout)
- `-c, --csv`: Include CSV headers in output
- `files`: Files to process (if none provided, reads from stdin)

## Output Format

```
<filename>,<word>,<# of times used>
```

With CSV headers (`-c` flag):

```
filename,word,count
<filename>,<word>,<# of times used>
```

## Example

Given a word list file (`example_words.txt`):

```
python
code
function
example
test
program
```

And a text file (`example_text.txt`):

```
This is an example text file for testing the Python program.
Python is a popular programming language.
```

Running:

```bash
python hib.py -w example_words.txt -c example_text.txt
```

Output:

```
filename,word,count
example_text.txt,code,1
example_text.txt,example,1
example_text.txt,program,1
example_text.txt,python,2
example_text.txt,test,1
```

## Requirements

- Python 3.6+
- No external dependencies (uses only standard library)
