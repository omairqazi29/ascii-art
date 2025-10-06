# ASCII Art Text Generator

Convert text into ASCII art banners with customizable characters.

## Usage

```bash
# Basic usage
python3 asciiart.py HELLO

# Custom character
python3 asciiart.py HELLO -c '*'
python3 asciiart.py "CODE ROCKS" --char '@'
```

## Example Output

```bash
$ python3 asciiart.py HELLO

H   H  EEEEE  L      L       OOO
H   H  E      L      L      O   O
HHHHH  EEEE   L      L      O   O
H   H  E      L      L      O   O
H   H  EEEEE  LLLLL  LLLLL   OOO
```

```bash
$ python3 asciiart.py COOL --char '*'

 ***   *****  *****  L
*   *  *   *  *   *  L
*      *   *  *   *  L
*   *  *   *  *   *  L
 ***    ***    ***   LLLLL
```

## Features

- Supports A-Z, 0-9, and basic punctuation
- Customizable output character
- Multi-word text support
- 5-line height ASCII font

## Requirements

- Python 3.x
