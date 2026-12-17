from ..lexer import Token
from ..skparser import SKNode
from .. import logger
from .. import error

class Combinator(object):
    def __init__(self, name="", operands=[], definition=None, nominated=False):
        self.name = name
        self.operands = operands
        self.definition = definition
        # debug code
        # if definition == None and not isinstance(self, SCombinator) and not isinstance(self, KCombinator):
        #     logger.log(self.name)
        self.nominated = nominated
        self.adjust()

    def adjust(self):
        pass
    
    def deepCopy(self):
        # logger.log("weeeee")
        return type(self)(self.name, [op.deepCopy() for op in self.operands], None if self.definition == None else self.definition.deepCopy(), self.nominated)

    def reduce(self, context=dict()):
        if self.definition == None:
            return self
        de = self.definition.deepCopy()
        de.operands += [op.deepCopy() for op in self.operands]
        return de

    def __repr__(self):
        if len(self.operands) == 0:
            return self.name
        return f"({self.name} {" ".join([op.__repr__() for op in self.operands])})"

    def __eq__(self, other):
        if type(self) != type(other):
            return False
        if len(self.operands) != len(other.operands):
            return False
        # if not isinstance(self, SCombinator) and not isinstance(self, KCombinator):
        #     logger.log(self.definition, other.definition)
        return self.name == other.name and all([self.operands[i] == other.operands[i] for i in range(len(self.operands))]) and self.definition == other.definition

class SCombinator(Combinator):
    def adjust(self):
        self.name = "S"
    
    def reduce(self, context=dict()):
        if len(self.operands) < 3:
            return self
        x = self.operands[0].deepCopy()
        y = self.operands[1].deepCopy()
        z = self.operands[2].deepCopy()
        y.operands += [z.deepCopy()]
        x.operands += [z, y] + [op.deepCopy() for op in self.operands[3:]]
        return x

class KCombinator(Combinator):
    def adjust(self):
        self.name = "K"
    
    def reduce(self, context=dict()):
        if len(self.operands) < 2:
            return self
        x = self.operands[0].deepCopy()
        y = self.operands[1].deepCopy()
        x.operands += [op.deepCopy() for op in self.operands[2:]]
        return x

def buildCombNode(node, context=dict()):
    if node.data.tokenValue == "S":
        return SCombinator(operands=[buildCombNode(op, context=context) for op in node.kids], nominated=node.nominated)
    elif node.data.tokenValue == "K":
        return KCombinator(operands=[buildCombNode(op, context=context) for op in node.kids], nominated=node.nominated)
    elif node.data.tokenValue in context:
        return Combinator(node.data.tokenValue, [buildCombNode(op, context=context) for op in node.kids], buildCombNode(context[node.data.tokenValue], context=context), node.nominated)
    return Combinator(node.data.tokenValue, [buildCombNode(op, context=context) for op in node.kids], nominated=node.nominated)

def reendow(node, context=dict()):
    if node.definition == None and node.name in context:
        node.definition = buildCombNode(context[node.name])
    for i in node.operands:
        reendow(i, context=context)