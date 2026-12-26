```markdown
# python-recursive-descent-parser-vm

A Python implementation of a recursive descent parser and interpreter using a Virtual Machine (VM) with robust error handling.

## Modules

### Parser (`src/parser.py`)
- Constructs an Abstract Syntax Tree (AST) from input expressions.

### Lexer (`src/lexer.py`)
- Tokenizes input into meaningful tokens for the parser to process.

### Virtual Machine (`src/vm.py`)
- Executes operations encoded in the AST's nodes using a stack-based execution model.

## Testing

To run tests, execute:
```bash
python -m unittest discover -s tests/
```
