"""Pytest plugin for the oracle harness runner (`-p oracle_probe`, on PYTHONPATH).

For every test defined in a test_karox_oracle*.py file it records the outcome, the
exception, the test-file line where the failure surfaced, and which statement lines
of the test function ran. Writes JSON to $ORACLE_PROBE_OUT at session end.
Works with Python 3.7+ and pytest 6+; it has no third-party imports.
"""
import ast
import json
import os
import sys

_RESULTS = {}
_LINES = set()
_STMTS = {}


def _is_oracle(path):
    return os.path.basename(str(path)).startswith("test_karox_oracle")


def _tracer(frame, event, arg):
    if event == "call" and _is_oracle(frame.f_code.co_filename):
        return _local
    return None


def _local(frame, event, arg):
    if event == "line":
        _LINES.add(frame.f_lineno)
    return _local


def _stmt_lines(item):
    fn = getattr(item, "function", None)
    code = getattr(fn, "__code__", None)
    if code is None:
        return []
    path = code.co_filename
    if path not in _STMTS:
        try:
            with open(path, encoding="utf-8") as fh:
                _STMTS[path] = ast.parse(fh.read())
        except Exception:
            _STMTS[path] = None
    tree = _STMTS[path]
    if tree is None:
        return []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == code.co_name:
            first = min([node.lineno] + [d.lineno for d in node.decorator_list])
            if first <= code.co_firstlineno <= node.body[0].lineno:
                return sorted({n.lineno for s in node.body for n in ast.walk(s) if isinstance(n, ast.stmt)})
    return []


def _entry(item):
    return _RESULTS.setdefault(item.nodeid, {"outcome": None, "phase": None})


def pytest_runtest_setup(item):
    _LINES.clear()


def pytest_runtest_call(item):
    if _is_oracle(item.fspath):
        sys.settrace(_tracer)


def pytest_runtest_teardown(item):
    sys.settrace(None)


def _fail_info(call, item):
    exc = call.excinfo
    info = {"exc": exc.typename, "msg": str(exc.value)[:400]}
    test_line, own_line, in_test = None, None, False
    name = getattr(getattr(item, "function", None), "__name__", None)
    tb = exc.tb
    while tb is not None:
        code = tb.tb_frame.f_code
        if _is_oracle(code.co_filename):
            test_line, in_test = tb.tb_lineno, True
            if code.co_name == name:
                own_line = tb.tb_lineno
        else:
            in_test = False
        tb = tb.tb_next
    info["line"] = own_line
    info["deep_line"] = test_line
    info["raised_in_test"] = in_test
    return info


try:
    import pytest

    @pytest.hookimpl(hookwrapper=True)
    def pytest_runtest_makereport(item, call):
        outcome = yield
        rep = outcome.get_result()
        if not _is_oracle(item.fspath):
            return
        e = _entry(item)
        if call.when == "call":
            sys.settrace(None)
            e["executed"] = sorted(_LINES)
            e["stmts"] = _stmt_lines(item)
        if rep.skipped:
            if e["outcome"] is None:
                e["outcome"] = "xfail" if hasattr(rep, "wasxfail") else "skipped"
                e["phase"] = call.when
            return
        if rep.failed:
            if call.when == "call":
                e["outcome"], e["phase"] = "failed", "call"
                if call.excinfo is not None:
                    e.update(_fail_info(call, item))
                    if e.get("line") is None:  # the test body never ran (setUp, wrapper): lifecycle error
                        e["outcome"] = "error"
            elif e["outcome"] in (None, "passed", "failed"):  # a teardown error outranks a failure
                e["outcome"], e["phase"] = "error", call.when
                if call.excinfo is not None:
                    e["exc"], e["msg"] = call.excinfo.typename, str(call.excinfo.value)[:400]
        elif call.when == "call" and e["outcome"] is None:
            e["outcome"], e["phase"] = ("xpass" if hasattr(rep, "wasxfail") else "passed"), "call"
except ImportError:  # pragma: no cover
    pass


def pytest_collectreport(report):
    if report.failed and _is_oracle(getattr(report, "fspath", "") or report.nodeid.split("::")[0]):
        _RESULTS["<collection>::" + report.nodeid] = {"outcome": "collect_error", "msg": str(report.longrepr)[-1500:]}


def pytest_sessionfinish(session, exitstatus):
    out = os.environ.get("ORACLE_PROBE_OUT")
    if out:
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(_RESULTS, fh)
