from . import sklogic
from .. import logger

class Assertion(object):
    def __init__(self, LHS, RHS, context=dict()):
        self.context = context
        self.LHS = self.convert(LHS, context)
        self.RHS = self.convert(RHS, context)

    def convert(self, subject, context=dict()):
        return subject

    def copy(self):
        return type(self)(self.LHS.deepCopy(), self.RHS.deepCopy())

    # equality only right now
    def __repr__(self):
        return f"{self.LHS.__repr__()} = {self.RHS.__repr__()}"

class SKAssertion(Assertion):
    def convert(self, subject, context=dict()):
        return sklogic.buildCombNode(subject, context)

class TruthEnv(object):
    def __init__(self, goal, context, model):
        self.goal = goal
        self.goalstatement = goal.__repr__()
        self.activeGoal = goal
        self.context = context # true theorems and stuff
        self.qed = False
        self.model = model

    def reduce(self, expr):
        expr = self.goal.convert(expr, self.context)
        sklogic.reendow(self.activeGoal.LHS, context=self.context)
        sklogic.reendow(expr, context=self.context)
        logger.log("defin", self.activeGoal.LHS.definition, expr.definition)
        if self.activeGoal.LHS != expr:
            logger.log("problem",self.activeGoal, expr)
            return False
        q = [expr]
        if expr.nominated:
            logger.log("r u sure", expr)
            expr = expr.reduce()
            self.activeGoal.LHS = expr.deepCopy()
            return True
        while len(q) != 0:
            curr = q.pop(0)
            for i in range(len(curr.operands)):
                logger.log("enter", curr.operands[i].nominated)
                if curr.operands[i].nominated == True:
                    logger.log("heave ho")
                    curr.operands[i] = curr.operands[i].reduce()
                    logger.log(curr.operands[i].definition)
                    q = []
                    break
                else:
                    q.append(curr.operands[i])
        self.activeGoal.LHS = expr.deepCopy()
        return True

    # move this soon
    def refl(self):
        if self.activeGoal.LHS == self.activeGoal.RHS:
            self.qed = True

    # move this soon
    def symm(self):
        self.activeGoal.LHS, self.activeGoal.RHS = self.activeGoal.RHS, self.activeGoal.LHS
    
    def __repr__(self):
        if self.qed:
            return f"All active goals solved! {self.goalstatement} is proven, QED."
        return f"""Active Goal: {self.activeGoal.__repr__()}"""

# Abstract Class
class Model(object):
    def __init__(self, axioms):
        pass

    def refl(self, var):
        pass

    def giveTruthEnv(self):
        pass