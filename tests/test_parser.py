```python
# tests/test_parser.py
import unittest
from src.parser import Parser, Token

class TestParser(unittest.TestCase):
    def setUp(self):
        self.lexer = Lexer('1 + 2 * 3 - 4 / 5')
        self.parser = Parser(self.lexer)

    def test_parse_expression(self):
        ast = self.parser.parse_expression()
        expected_ast = Node(value=7, operator='-')
        expected_ast.children.append(Node(value=1))
        expected_ast.children.append(Node(value=Node(value=2, operator='*'), children=[Node(value=3), Node(value=4, operator='/'), Node(value=5)]))

        self.assertEqual(ast.value, 7)
        self.assertEqual(ast.operator, '-')
        self.assertEqual(len(ast.children), 2)
```
