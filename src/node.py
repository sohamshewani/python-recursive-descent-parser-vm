```python
# src/node.py
from typing import Union, Callable, List, Tuple

class Node:
    def __init__(self, value: Union[int, float], operator=None):
        self.value = value
        self.operator = operator
        self.children: List[Node] = []

    @property
def evaluate(self) -> Union[int, float]:
        if self.operator:
            op_map = {
                '+': lambda x, y: x + y,
                '-': lambda x, y: x - y,
                '*': lambda x, y: x * y,
                '/': lambda x, y: x / y
            }
            if self.operator in op_map:
                left = self.children[0].evaluate()
                right = self.children[1].evaluate()
                return op_map[self.operator](left, right)
        else:
            return self.value
```
