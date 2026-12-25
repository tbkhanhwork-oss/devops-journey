import ast


def test_app_syntax_valid():
    with open("app.py") as f:
        ast.parse(f.read())


def test_app_has_routes():
    with open("app.py") as f:
        code = f.read()
    assert "/health" in code
    assert "/todos" in code
