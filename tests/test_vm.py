```python
# tests/test_vm.py
import unittest
from src.vm import VM, ExecutionError

class TestVM(unittest.TestCase):
    def test_execute(self):
        vm = VM()
        ast = Node(value=7, operator='-')
        ast.children.append(Node(value=1))
        ast.children.append(Node(value=Node(value=2, operator='*'), children=[Node(value=3), Node(value=4, operator='/'), Node(value=5)]))

        result = vm.execute(ast)
        self.assertEqual(result, 7 - (2 * (3 / 4) + 1))

    def test_stack_underflow(self):
        vm = VM()
        ast = Node(operator='*')
        with self.assertRaises(ExecutionError):
            vm.execute(ast)
```
