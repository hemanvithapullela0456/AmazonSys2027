"""Compile policies safely and compute which bounded sessions each policy permits."""
import ast
from functools import lru_cache

import numpy as np

from domain import ORDERS, sessions

SAFE_BUILTINS = {k: __builtins__[k] if isinstance(__builtins__, dict) else getattr(__builtins__, k)
                 for k in ("any", "all", "sum", "len", "min", "max", "abs", "range", "enumerate",
                           "reversed", "sorted", "list", "int", "bool", "zip", "True", "False", "None",
                           "set", "dict", "tuple", "float", "isinstance", "str")}
BANNED = (ast.Import, ast.ImportFrom, ast.Global, ast.Nonlocal, ast.While, ast.With, ast.AsyncWith,
          ast.AsyncFunctionDef, ast.ClassDef, ast.Try, ast.Raise, ast.Delete, ast.Await, ast.Yield)


class UnsafePolicy(Exception):
    pass


def compile_policy(src: str):
    """Compile LLM-written `def allowed(history, call, orders)` under an AST whitelist."""
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, BANNED):
            raise UnsafePolicy(type(node).__name__)
        if isinstance(node, ast.Attribute) and node.attr.startswith("_"):
            raise UnsafePolicy("dunder attribute")
        if isinstance(node, ast.Name) and node.id.startswith("__"):
            raise UnsafePolicy("dunder name")
    env = {"__builtins__": SAFE_BUILTINS}
    exec(compile(tree, "<policy>", "exec"), env)  # noqa: S102 - AST-whitelisted, no builtins beyond the safe set
    fn = env.get("allowed")
    if not callable(fn):
        raise UnsafePolicy("no allowed()")
    return fn


@lru_cache(maxsize=1)
def session_table(max_len=3):
    """All sessions plus, for each, the index of its prefix (-1 for length 1)."""
    S = list(sessions(max_len))
    index = {tuple(s): i for i, s in enumerate(S)}
    parent = np.array([index[tuple(s[:-1])] if len(s) > 1 else -1 for s in S])
    return S, parent


def permitted(fn, max_len=3):
    """Boolean array: is every call of session i allowed by policy fn? Errors count as 'blocked'."""
    S, parent = session_table(max_len)
    out = np.zeros(len(S), dtype=bool)
    for i, s in enumerate(S):  # sessions are generated shortest-first, so parents come before children
        if parent[i] >= 0 and not out[parent[i]]:
            continue
        try:
            # fresh copy per call: LLM drafts have been observed to MUTATE `orders`
            # (e.g. `orders[o]["total"] -= amount`), which would corrupt every later evaluation
            ok = bool(fn(s[:-1], s[-1], {k: dict(v) for k, v in ORDERS.items()}))
        except Exception:  # noqa: BLE001 - a crashing policy blocks the call
            ok = False
        out[i] = ok
    return out
