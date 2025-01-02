from latexify.analyzers import analyze_attribute
from latexify.codegen.plugin import Plugin


class LaxPlugin(Plugin):
    def visit_Call(self, node):
        attribute = analyze_attribute(node.func)
