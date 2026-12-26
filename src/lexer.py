```python
# src/lexer.py
class Lexer:
    def __init__(self, input):
        self.input = iter(input)
        self.current_char = next(self.input)
        self.pos = 0

    def advance(self):
        self.pos += 1
        try:
            self.current_char = next(self.input)
        except StopIteration:
            self.current_char = None

    def get_next_token(self):
        while self.current_char is not None and self.current_char.isspace():
            self.advance()

        if self.current_char is None:
            return Token('EOF', '')

        if self.current_char.isdigit():
            num = ''
            while self.current_char is not None and (self.current_char.isdigit() or self.current_char == '.'):
                num += self.current_char
                self.advance()
            return Token('NUMBER', float(num))

        if self.current_char in '+-*/':
            token = self.current_char
            self.advance()
            return Token(token, token)

        raise SyntaxError(f'Unexpected character: {self.current_char}')
```
