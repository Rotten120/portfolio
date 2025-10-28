class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def push(self, data):
        new_node = Node(data)
        if self.top:
            new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return None
        popped_node = self.top
        self.top = self.top.next
        popped_node.next = None
        return popped_node.data

    def peek(self):
        if self.top:
            return self.top.data
        return None

    def __iter__(self):
        li = []
        current_node = self.top
        while current_node:
            li = [current_node.data] + li
            current_node = current_node.next
        return iter(li)

    def __str__(self):
        out = ""
        current_node = self.top
        while current_node:
            out = current_node.data + out
            current_node = current_node.next
        return out


def get_postfix(inp: str) -> Stack:
    out = Stack()
    ops = Stack()

    PRECEDE = {
        None: None, '+': 1, '-': 1,
        '*': 2, '/': 2, '^': 3
    }

    # TRANSFERS ELES FROM OPS TO OUT UNTIL A CONDITION IS MET
    def transfer(is_char_op: bool = False, token: chr = None):
        nonlocal ops
        nonlocal PRECEDE

        ops_on_top = ops.peek()
        token_precede = PRECEDE[token]
        while ops_on_top:
            if ops_on_top == '(':
                ops.pop()
                break
            if (is_char_op and PRECEDE[ops_on_top] <= token_precede):
                break
            out.push(ops.pop())
            ops_on_top = ops.peek()

    for token in inp:
        if token.isalnum():
            out.push(token)
        elif token == '(':
            ops.push(token)
        elif token == ')':
            transfer()
        elif token in PRECEDE:
            transfer(True, token)
            ops.push(token)
        else:
            raise ValueError(f"Invalid character in input ('{token}' was used)")

    while ops.top:
        out.push(ops.pop())
    return out
