"""Small static-analysis experiment. Never import or run the source being scanned."""

import ast
from collections import Counter
from pathlib import Path

FUNCTIONS = (ast.FunctionDef, ast.AsyncFunctionDef)


def functions(tree, module):
    for node in tree.body:
        if isinstance(node, FUNCTIONS):
            yield f"{module}.{node.name}", node
        if isinstance(node, ast.ClassDef):
            for method in node.body:
                if isinstance(method, FUNCTIONS):
                    yield f"{module}.{node.name}.{method.name}", method


def local_calls(fn, classes):
    """Resolve direct method calls on single-assignment constructor results."""
    writes = Counter()
    for node in ast.walk(fn):
        if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
            writes[node.id] += 1
        elif isinstance(node, ast.arg):
            writes[node.arg] += 1
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for name in node.names:
                writes[name.asname or name.name.split(".")[0]] += 1
        elif isinstance(node, (ast.Global, ast.Nonlocal)):
            writes.update(node.names)
        elif isinstance(node, ast.ExceptHandler) and node.name:
            writes[node.name] += 1

    # A binding must be in the function's outer block and precede its use.
    locals_ = {}
    for statement in fn.body:
        todo = [statement]
        while todo:
            node = todo.pop()
            if isinstance(node, (*FUNCTIONS, ast.ClassDef, ast.Lambda)):
                continue
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                var = node.func.value
                if isinstance(var, ast.Name) and var.id in locals_:
                    yield f"{locals_[var.id]}.{node.func.attr}"
            todo.extend(ast.iter_child_nodes(node))
        if not isinstance(statement, ast.Assign) or len(statement.targets) != 1:
            continue
        name, value = statement.targets[0], statement.value
        if not isinstance(name, ast.Name) or writes[name.id] != 1:
            continue
        if isinstance(value, ast.Call) and isinstance(value.func, ast.Name):
            ctor = value.func.id
            if ctor in classes and not writes[ctor]:
                locals_[name.id] = classes[ctor]


def add_receiver_edges(root, graph):
    """Consider explicit absolute imports and classes in the current module."""
    result = graph.copy()
    for path in sorted({data["file"] for _, data in graph.nodes(data=True)}):
        path = Path(path)
        module = ".".join(path.relative_to(root).with_suffix("").parts)
        tree = ast.parse(path.read_text(encoding="utf-8"))
        classes = {}
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                classes[node.name] = f"{module}.{node.name}"
            if isinstance(node, ast.ImportFrom) and not node.level and node.module:
                for name in node.names:
                    classes[name.asname or name.name] = f"{node.module}.{name.name}"
        for source, node in functions(tree, module):
            if source not in graph:
                continue
            for target in local_calls(node, classes):
                if target in graph and graph.nodes[target]["is_method"]:
                    result.add_edge(source, target)
    return result
