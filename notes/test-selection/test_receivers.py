import ast
import textwrap
import unittest

from receivers import local_calls


def targets(source):
    fn = ast.parse("def test_case():\n" + textwrap.indent(textwrap.dedent(source), "    ")).body[0]
    return list(local_calls(fn, {"Engine": "demo.Engine"}))


class ReceiverTests(unittest.TestCase):
    def test_direct_assignment_followed_by_loop(self):
        self.assertEqual(
            targets("""
            engine = Engine(seed=2)
            for _ in range(3):
                engine.tick()
        """),
            ["demo.Engine.tick"],
        )

    def test_skip_reassignments(self):
        self.assertEqual(
            targets("""
            e = Engine()
            if alternative:
                e = other()
            e.tick()
        """),
            [],
        )

    def test_skip_chained_factory_call(self):
        self.assertEqual(targets("e = Engine().connect()\ne.tick()"), [])

    def test_skip_branch_local_assignment(self):
        self.assertEqual(targets("if enabled:\n    e = Engine()\ne.tick()"), [])

    def test_skip_reads_before_binding(self):
        self.assertEqual(targets("e.tick()\ne = Engine()"), [])

    def test_skip_nested_scopes(self):
        self.assertEqual(
            targets("""
            e = Engine()
            def later():
                return e.tick()
            callback = lambda: e.run()
        """),
            [],
        )

    def test_skip_shadowed_constructor(self):
        self.assertEqual(targets("Engine = other\ne = Engine()\ne.tick()"), [])
