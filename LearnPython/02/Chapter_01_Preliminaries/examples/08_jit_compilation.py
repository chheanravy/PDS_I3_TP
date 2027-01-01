"""1.2 — Example 08: JIT compilation."""

from importlib.util import find_spec
if find_spec("numba") is not None:
    from numba import njit
    @njit
    def calculate_sum(n):
        total = 0
        for i in range(n):
            total += i
        return total
    print(calculate_sum(1000))
else:
    print("Numba not installed; equivalent Python result:", sum(range(1000)))
