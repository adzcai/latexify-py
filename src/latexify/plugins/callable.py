import ast
from latexify.codegen.plugin import Plugin


class CallablePlugin(Plugin):
    def visit_Subscript(self, node: ast.Subscript):
        if (
            isinstance(node.value, ast.Name)
            and node.value.id == "Callable"
            and isinstance(node.slice, ast.Tuple)
            and len(elts := node.slice.elts) == 2
        ):
            args, return_type = elts
            if not isinstance(args, ast.List):
                raise NotImplementedError

            args_latex = self.visit_and_join(args.elts, r" \times ")
            return_type_latex = self.visit(return_type)

            return rf"({args_latex}) \rightarrow {return_type_latex}"

        raise NotImplementedError
