import os
import sqlite3
import subprocess

import pytest

import exercise4
from exercise4 import *


# bug report 1
def test_r1_admin_password_is_not_hardcoded():
    import ast
    import inspect

    module = inspect.getmodule(check_admin)
    source = inspect.getsource(module)
    tree = ast.parse(source)

    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if (
                    isinstance(target, ast.Name)
                    and target.id == "ADMIN_PASSWORD"
                ):
                    assert not (
                        isinstance(node.value, ast.Constant)
                        and isinstance(node.value.value, str)
                        and node.value.value != ""
                    ), "Administrator password must not be hardcoded"

        elif isinstance(node, ast.AnnAssign):
            if (
                isinstance(node.target, ast.Name)
                and node.target.id == "ADMIN_PASSWORD"
            ):
                assert not (
                    isinstance(node.value, ast.Constant)
                    and isinstance(node.value.value, str)
                    and node.value.value != ""
                ), "Administrator password must not be hardcoded"


# bug report 2
def test_r2_find_user_handles_special_characters():
    import sqlite3

    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE users (username TEXT)")
        db.execute("INSERT INTO users (username) VALUES (?)", ("O'Brien",))
        result = find_user(db, "O'Brien")
        assert result == ("O'Brien",)
    finally:
        db.close()
