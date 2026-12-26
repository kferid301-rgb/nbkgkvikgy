import ast, math
from types import FunctionType

NAMES = {n: getattr(math, n) for n in ("sqrt", "sin", "cos", "tan", "log", "log10", "exp", "pi", "e")}
NAMES["factorial"] = lambda n: math.gamma(n + 1) if n >= 0 and n == int(n) else math.sqrt(-1)
ALLOWED = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Call, ast.Name, ast.Load, ast.Constant,
           ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.UAdd, ast.USub)

def full_calculator(func):
    safe = FunctionType(func.__code__, {"__builtins__": {"eval": eval}, **NAMES})

    def wrapper(expression):
        try:
            tree = ast.parse(expression.strip().replace("^", "**"), mode="eval")
            for node in ast.walk(tree):
                if not isinstance(node, ALLOWED):
                    raise ValueError("недопустимая конструкция")
                if isinstance(node, ast.Constant):
                    if type(node.value) not in (int, float):
                        raise ValueError("разрешены только числа")
                    node.value = float(node.value)   # чтобы 9**9**9 не подвесило программу
            result = float(safe(ast.unparse(tree)))
            return float(f"{result:.12g}")
        except Exception as error:
            print(f"Ошибка в '{expression}': {type(error).__name__}: {error}")

    return wrapper

@full_calculator
def calculate(expression):
    return eval(expression)