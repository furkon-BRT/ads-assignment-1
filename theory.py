from __future__ import annotations

import hashlib
import json
from pathlib import Path


def get_student_params(student_id: str) -> dict[str, int]:
    """Generate deterministic proof coefficients personalized to student_id.

    Do NOT modify this function. The autograder uses the same formula
    with the student_id from student.json to verify your witnesses.
    """
    cleaned = str(student_id).strip()
    digest = int(hashlib.sha256(cleaned.encode("utf-8")).hexdigest(), 16)
    return {
        # Big-O: t_O(n) = a1 * n^2 + b1 * n + d1 in O(n^2)
        "a1": 3 + (digest % 7),
        "b1": 10 + ((digest >> 4) % 5) * 5,
        "d1": 20 + ((digest >> 8) % 6) * 20,
        # Big-Omega: t_Omega(n) = a2 * n^3 - b2 * n^2 in Omega(n^3)
        "a2": 3 + ((digest >> 12) % 6),
        "b2": 6 + ((digest >> 16) % 5) * 4,
        # Big-Theta: t_Theta(n) = a3 * n^2 - b3 * n + d3 in Theta(n^2)
        "a3": 2 + ((digest >> 20) % 5),
        "b3": 4 + ((digest >> 24) % 5) * 2,
        "d3": 2 + ((digest >> 28) % 5) * 2,
    }

# ==============================================================================
# Part 2A: Tight Big-O Classification of Code Snippets (1 Point)
# ==============================================================================
# Analyze the worst-case time complexity of each snippet below as a function of n.
# Allowed answers (choose the tightest Big-O from the 7 fundamental classes):
#   "O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", "O(n^3)", "O(2^n)"
#
# snippet_1:
#     total = 0
#     for i in range(n):
#         for j in range(200):
#             total += i + j
#
# snippet_2:
#     k = 1
#     steps = 0
#     while k < n:
#         k *= 3
#         steps += 1
#
# snippet_3:
#     total = 0
#     for i in range(n):
#         m = n
#         while m > 1:
#             total += 1
#             m //= 2
#
# snippet_4:
#     total = 0
#     for i in range(n):
#         for j in range(i, n, 2):
#             total += 1
#
# snippet_5:
#     total = 0
#     for i in range(n):
#         for j in range(i, n):
#             for k in range(j, n):
#                 total += 1

def snippet_complexities() -> dict[str, str]:
    """Return a dict mapping 'snippet_1'..'snippet_5' to their tight Big-O class."""
    return {
        "snippet_1": "O(n)", # Linear time ลูปนอกวิ่งตามจำนวน n ลูปในวิ่งตามจำนวนคงที่ 200 
        "snippet_2": "O(log n)",# Logarithmic time เนื่องจาก k เพิ่มขึ้นเป็น 3 เท่าในแต่ละรอบของลูป while
        "snippet_3": "O(n log n)",# Linearithmic time ลูปนอกวิ่งตามจำนวน n ลูปในลดค่าของ m ลงครึ่งหนึ่งในแต่ละรอบของลูป while
        "snippet_4": "O(n^2)",# Quadratic time ลูปนอกวิ่งตามจำนวน n ลูปในวิ่งตามจำนวน n/2 ในแต่ละรอบของลูป for
        "snippet_5": "O(n^3)",# Cubic time ลูปนอกวิ่งตามจำนวน n ลูปกลางวิ่งตามจำนวน n ลูปในวิ่งตามจำนวน n ในแต่ละรอบของลูป for
    }

# ==============================================================================
# Part 2B: Formal Asymptotic Witness Proofs — Personalized to Your Student ID (1 Point)
# ==============================================================================
# Run `python theory.py` AFTER updating student.json to see YOUR exact equations!
# There are infinitely many valid witnesses; the autograder checks the formal
# inequalities mathematically for all integers n >= n0.

# Student ID 6801012610014:
#   t_O(n)     = 7n^2 + 15n + 100
#   t_Omega(n) = 8n^3 - 10n^2
#   t_Theta(n) = 5n^2 - 4n + 2

def big_o_witness() -> tuple[float, int]:
    """Return (c, n0) proving t_O(n) = a1*n^2 + b1*n + d1 is in O(n^2).

    Requirements:
      - c > 0 and n0 >= 0 (n0 is an integer)
      - 0 <= t_O(n) <= c * n^2 for ALL integers n >= n0
    """
    # For n >= 1, 15n <= 15n^2 and 100 <= 100n^2
    # => t_O(n) <= (7 + 15 + 100) n^2 = 122 n^2
    return (122, 1)

def big_omega_witness() -> tuple[float, int]:
    """Return (c, n0) proving t_Omega(n) = a2*n^3 - b2*n^2 is in Omega(n^3).

    Requirements:
      - c > 0 and n0 >= 0 (n0 is an integer)
      - t_Omega(n) >= c * n^3 for ALL integers n >= n0
    """
    # 8n^3 - 10n^2 >= 4n^3 <=> 4n^3 >= 10n^2 <=> n >= 2.5 -> n0 = 3
    return (4, 3)

def big_theta_witness() -> tuple[float, float, int]:
    """Return (c1, c2, n0) proving t_Theta(n) = a3*n^2 - b3*n + d3 is in Theta(n^2).

    Requirements:
      - c1 > 0, c2 > 0, and n0 >= 0 (n0 is an integer)
      - c2 * n^2 <= t_Theta(n) <= c1 * n^2 for ALL integers n >= n0
    """
    # Upper : 5n^2 - 4n + 2 <= 5n^2 + 2 <= 7n^2 for n >= 1         -> c1 = 7
    # Lower : 5n^2 - 4n + 2 >= 2.5n^2 when 2.5n^2 >= 4n (n >= 1.6) -> c2 = 2.5
    # n0 = 2
    return (7, 2.5, 2)

def _print_personalized_equations() -> None:
    student_file = Path(__file__).resolve().parent / "student.json"
    try:
        data = json.loads(student_file.read_text(encoding="utf-8"))
        student_id = str(data.get("student_id", "")).strip()
    except Exception as exc:
        print(f"Could not read student.json: {exc}")
        return

    if not student_id or "REPLACE" in student_id:
        print("Please update student.json with your real student_id first.")
        return

    p = get_student_params(student_id)
    print(f"Personalized Asymptotic Equations for Student ID: {student_id}")
    print("-" * 60)
    print(f"1. Big-O:     t_O(n)     = {p['a1']}n^2 + {p['b1']}n + {p['d1']}   in O(n^2)")
    print(f"2. Big-Omega: t_Omega(n) = {p['a2']}n^3 - {p['b2']}n^2          in Omega(n^3)")
    print(f"3. Big-Theta: t_Theta(n) = {p['a3']}n^2 - {p['b3']}n + {p['d3']}   in Theta(n^2)")

if __name__ == "__main__":
    _print_personalized_equations()
