#!/usr/bin/env python3
"""Interpreter pattern — recursive descent expression evaluator."""
class Expr:
    def eval(self,env):raise NotImplementedError
class Const(Expr):
    def __init__(self,v):self.v=v
    def eval(self,env):return self.v
class Var(Expr):
    def __init__(self,name):self.name=name
    def eval(self,env):return env.get(self.name,0)
class Add(Expr):
    def __init__(self,a,b):self.a=a;self.b=b
    def eval(self,env):return self.a.eval(env)+self.b.eval(env)
class Mul(Expr):
    def __init__(self,a,b):self.a=a;self.b=b
    def eval(self,env):return self.a.eval(env)*self.b.eval(env)
class Let(Expr):
    def __init__(self,name,val,body):self.name=name;self.val=val;self.body=body
    def eval(self,env):
        new_env=dict(env);new_env[self.name]=self.val.eval(env)
        return self.body.eval(new_env)
def main():
    # let x = 3 in x * (x + 2)
    expr=Let("x",Const(3),Mul(Var("x"),Add(Var("x"),Const(2))))
    print(f"Result: {expr.eval({})}")
if __name__=="__main__":main()
