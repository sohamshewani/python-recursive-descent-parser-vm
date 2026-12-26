```python
# src/vm.py
class VM:
    def __init__(self):
        self.stack: List[Union[int, float]] = []

    def execute(self, ast: Node) -> Union[int, float]:
        try:
            return ast.evaluate()
        except IndexError as e:
            raise ExecutionError('Stack underflow') from e
        except ZeroDivisionError as e:
            raise ExecutionError('Division by zero') from e
```
