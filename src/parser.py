```python
# src/parser.py
class Parser:
    def __init__(self, lexer):
        self.lexer = lexer
        self.current_token = None
        self.next()

    def next(self):
        self.current_token = self.lexer.get_next_token()

    def parse_expression(self):
        return self.parse_addition()

    def parse_addition(self):
        left = self.parse_multiplication()
        while self.current_token.type in ('PLUS', 'MINUS'):
            token_type = self.current_token.type
            self.next()
            right = self.parse_multiplication()
            left = self.evaluate_binop(left, right, token_type)
        return left

    def parse_multiplication(self):
        left = self.parse_unary()
        while self.current_token.type in ('MULT', 'DIV'):
            token_type = self.current_token.type
            self.next()
            right = self.parse_unary()
            left = self.evaluate_binop(left, right, token_type)
        return left

    def parse_unary(self):
        if self.current_token.type == 'MINUS':
            self.next()
            return -self.parse_primary()
        return self.parse_primary()

    def parse_primary(self):
        token = self.current_token
        if token.type == 'NUMBER':
            value = int(token.value)
            self.next()
            return value
        elif token.type in ('PLUS', 'MINUS'):
            self.next()
            return -self.parse_unary()
        raise SyntaxError(f'Unexpected token: {token.type}')

    def evaluate_binop(self, left, right, op):
        if op == 'PLUS':
            return left + right
        elif op == 'MINUS':
            return left - right
        elif op == 'MULT':
            return left * right
        elif op == 'DIV':
            return left / right
        raise SyntaxError(f'Unsupported operation: {op}')

    def parse(self):
        ast = self.parse_expression()
        if self.current_token.type != 'EOF':
            raise SyntaxError('Unexpected token at end of expression')
        return ast
```
