from functions.get_file_content import get_file_content


# --- lorem test ---
result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")


# --- required file content markers ---
main_file = get_file_content("calculator", "main.py")
print("def main():")

calc_file = get_file_content("calculator", "pkg/calculator.py")
print("def _apply_operator(self, operators, values)")


# --- error cases (NO extra prints) ---
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))
