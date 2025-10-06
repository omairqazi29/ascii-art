#!/usr/bin/env python3
import argparse

# ASCII art font (simple 3-line font)
FONT = {
    'A': ['  A  ', ' A A ', 'AAAAA', 'A   A', 'A   A'],
    'B': ['BBBB ', 'B   B', 'BBBB ', 'B   B', 'BBBB '],
    'C': [' CCC ', 'C   C', 'C    ', 'C   C', ' CCC '],
    'D': ['DDDD ', 'D   D', 'D   D', 'D   D', 'DDDD '],
    'E': ['EEEEE', 'E    ', 'EEEE ', 'E    ', 'EEEEE'],
    'F': ['FFFFF', 'F    ', 'FFFF ', 'F    ', 'F    '],
    'G': [' GGG ', 'G    ', 'G  GG', 'G   G', ' GGG '],
    'H': ['H   H', 'H   H', 'HHHHH', 'H   H', 'H   H'],
    'I': ['IIIII', '  I  ', '  I  ', '  I  ', 'IIIII'],
    'J': ['JJJJJ', '    J', '    J', 'J   J', ' JJJ '],
    'K': ['K   K', 'K  K ', 'KKK  ', 'K  K ', 'K   K'],
    'L': ['L    ', 'L    ', 'L    ', 'L    ', 'LLLLL'],
    'M': ['M   M', 'MM MM', 'M M M', 'M   M', 'M   M'],
    'N': ['N   N', 'NN  N', 'N N N', 'N  NN', 'N   N'],
    'O': [' OOO ', 'O   O', 'O   O', 'O   O', ' OOO '],
    'P': ['PPPP ', 'P   P', 'PPPP ', 'P    ', 'P    '],
    'Q': [' QQQ ', 'Q   Q', 'Q   Q', 'Q  Q ', ' QQ Q'],
    'R': ['RRRR ', 'R   R', 'RRRR ', 'R  R ', 'R   R'],
    'S': [' SSS ', 'S    ', ' SSS ', '    S', 'SSSS '],
    'T': ['TTTTT', '  T  ', '  T  ', '  T  ', '  T  '],
    'U': ['U   U', 'U   U', 'U   U', 'U   U', ' UUU '],
    'V': ['V   V', 'V   V', 'V   V', ' V V ', '  V  '],
    'W': ['W   W', 'W   W', 'W W W', 'WW WW', 'W   W'],
    'X': ['X   X', ' X X ', '  X  ', ' X X ', 'X   X'],
    'Y': ['Y   Y', ' Y Y ', '  Y  ', '  Y  ', '  Y  '],
    'Z': ['ZZZZZ', '   Z ', '  Z  ', ' Z   ', 'ZZZZZ'],
    '0': [' 000 ', '0   0', '0   0', '0   0', ' 000 '],
    '1': ['  1  ', ' 11  ', '  1  ', '  1  ', '11111'],
    '2': [' 222 ', '2   2', '   2 ', '  2  ', '22222'],
    '3': ['33333', '    3', ' 333 ', '    3', '3333 '],
    '4': ['4   4', '4   4', '44444', '    4', '    4'],
    '5': ['55555', '5    ', '5555 ', '    5', '5555 '],
    '6': [' 666 ', '6    ', '6666 ', '6   6', ' 666 '],
    '7': ['77777', '    7', '   7 ', '  7  ', ' 7   '],
    '8': [' 888 ', '8   8', ' 888 ', '8   8', ' 888 '],
    '9': [' 999 ', '9   9', ' 9999', '    9', ' 999 '],
    ' ': ['     ', '     ', '     ', '     ', '     '],
    '!': ['  !  ', '  !  ', '  !  ', '     ', '  !  '],
    '?': [' ??? ', '?   ?', '   ? ', '     ', '  ?  '],
    '.': ['     ', '     ', '     ', '     ', '  .  '],
    ',': ['     ', '     ', '     ', '  ,  ', ' ,   '],
}


def text_to_ascii(text, char='#'):
    """Convert text to ASCII art."""
    text = text.upper()
    lines = ['', '', '', '', '']

    for letter in text:
        if letter in FONT:
            for i, line in enumerate(FONT[letter]):
                # Replace character with custom char
                lines[i] += line.replace(letter, char) + '  '
        else:
            # Unknown character, use spaces
            for i in range(5):
                lines[i] += '       '

    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(
        description='Convert text to ASCII art'
    )
    parser.add_argument(
        'text',
        nargs='+',
        help='Text to convert to ASCII art'
    )
    parser.add_argument(
        '-c', '--char',
        default='#',
        help='Character to use for ASCII art (default: #)'
    )

    args = parser.parse_args()
    text = ' '.join(args.text)

    ascii_art = text_to_ascii(text, args.char)
    print(ascii_art)


if __name__ == '__main__':
    main()
