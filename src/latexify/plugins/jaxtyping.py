import ast

from latexify.codegen.plugin import Plugin


class JaxTypingPlugin(Plugin):
    def visit_Name(self, node):
        if node.id == "float":
            return r"\mathbb{R}"
        if node.id in [
            "int",
            "Int",
            "Integer",
        ]:
            return r"\mathbb{Z}"
        if node.id == "UInt":
            return r"\mathbb{N}"
        raise NotImplementedError

    def visit_Subscript(self, node: ast.Subscript):
        if (
            isinstance(node.value, ast.Name)
            and node.value.id in ("Float", "Int")
            and isinstance(node.slice, ast.Tuple)
            and len(elts := node.slice.elts) == 2
            and isinstance(elts[0], ast.Name)
            and elts[0].id == "Array"
            and isinstance(elts[1], ast.Constant)
            and isinstance(dim := elts[1].value, str)
        ):
            dim = r" \times ".join(dim.strip().split())
            return r"\mathbb{R}^{" + dim + r"}"
        raise NotImplementedError
