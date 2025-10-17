# HIB is a work frequency system

It needs to do the following

- Take it a list of words from a file denoted with a -w or --words flag
- sweep through a list of files or stdin
- denote the frequency of the words in an output file denoted with -o or --output or stdout in this format:

```
<filename>,<word>,<# of times used>

- Also include an option to include CSV headers with -c or --csv
```
