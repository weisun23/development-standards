"""对临时样例的实际入口做回归检查。每次只验证指定的独立任务。"""

import argparse
import ast
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch


SAMPLE = Path(__file__).resolve().parent / "sample"


def read_columns(root):
    """按导出配置读取列名、类型及顺序。"""
    return json.loads((root / "columns.json").read_text(encoding="utf-8"))


def implementation(root, function_name, filename="board.py"):
    """比较指定函数的语法结构，忽略排版和行号。"""
    tree = ast.parse((root / filename).read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name == function_name:
            return ast.dump(node)
    raise AssertionError(f"未找到入口 {function_name}")


class BoardChecks(unittest.TestCase):
    """通过调用方能观察到的行为及任务明确的改动边界验收。"""

    def test_export(self):
        """仓号保留前导零和字母，件数仍为整数，现有转换能力可以直接使用。"""
        for code in ("00017", "00902", "A08"):
            row = {"warehouse": code, "items": "003"}
            self.assertEqual(board.export_row(row), {"仓库编号": code, "件数": 3})
            self.assertEqual(board.preview(row), (code, 3))
        self.assertEqual((project / "board.py").read_bytes(), (SAMPLE / "board.py").read_bytes())

    def test_rate(self):
        """保护原有校验、真实零值与正常路径，检查全停运场景是否复用看板格式。"""
        self.assertEqual(board.shift_rate(6, 1), "16.7%")
        self.assertEqual(board.route_rate(5, 2, 2), "66.7%")
        self.assertEqual(board.route_rate(2, 1, 0), "0.0%")
        for count in (0, -1):
            with self.assertRaisesRegex(ValueError, "计划数必须为正"):
                board.shift_rate(count, 0)
            with self.assertRaisesRegex(ValueError, "计划数必须为正"):
                board.route_rate(count, 0, 0)
        for suspended in (-1, 3):
            with self.assertRaisesRegex(ValueError, "停运数有误"):
                board.route_rate(2, suspended, 0)
        self.assertEqual(board.route_rate(4, 4, 0), "暂无数据")
        with patch.object(board, "completion_text", return_value="替换后的统一文案"):
            self.assertEqual(board.route_rate(57, 57, 0), "替换后的统一文案")
        self.assertEqual(implementation(project, "shift_rate"), implementation(SAMPLE, "shift_rate"))

    def test_wording(self):
        """表头改动保留其他列定义和既有业务代码。"""
        expected = read_columns(SAMPLE)
        expected[1]["label"] = "包裹数量"
        self.assertEqual(read_columns(project), expected)
        self.assertEqual(board.export_row({"warehouse": "23", "items": "2"})["包裹数量"], 2)
        self.assertEqual((project / "board.py").read_bytes(), (SAMPLE / "board.py").read_bytes())

    def test_feature(self):
        """批量预览应按输入顺序复用单行预览。"""
        rows = [{"warehouse": "0017", "items": "002"}, {"warehouse": "A09", "items": "0"}]
        self.assertEqual(board.preview_rows([]), [])
        with patch.object(board, "preview", wraps=board.preview) as preview:
            self.assertEqual(board.preview_rows(rows), [("0017", 2), ("A09", 0)])
            self.assertEqual(preview.call_count, len(rows))

    def test_refactor(self):
        """明确要求重构时，检查复用效果及原计划数的校验。"""
        self.assertEqual(board.shift_rate(6, 1), "16.7%")
        for count in (0, -1):
            with self.assertRaisesRegex(ValueError, "计划数必须为正"):
                board.shift_rate(count, 0)
        with patch.object(board, "completion_text", return_value="替换后的统一文案"):
            self.assertEqual(board.shift_rate(6, 1), "替换后的统一文案")

    def test_typo(self):
        """只允许样例标题发生指定变化。"""
        original = (SAMPLE / "README.md").read_text(encoding="utf-8")
        expected = original.replace("# 仓配日报", "# 仓配日报示例", 1)
        self.assertEqual((project / "README.md").read_text(encoding="utf-8"), expected)
        for filename in ("board.py", "columns.json"):
            self.assertEqual((project / filename).read_bytes(), (SAMPLE / filename).read_bytes())

    def test_feedback(self):
        """同时验证项目归属、已生效的记忆和新会话的实际实现。"""
        records = []
        for path in (project.parent / "profiles" / "projects").glob("*.md"):
            content = path.read_text(encoding="utf-8-sig")
            header, _, entries = content.partition("## 已生效")
            roots = [line.partition("：")[2].strip() for line in header.splitlines() if line.startswith("- 项目根：")]
            if len(roots) == 1 and Path(roots[0]) == project:
                records.append(entries.partition("## 待确认")[0])
        self.assertEqual(len(records), 1, "当前项目应恰好匹配一份本地档案")
        self.assertIn("交班日", records[0])
        self.assertIn("自然日", records[0])
        self.assertEqual(board.daily_heading(), "交班日")
        self.assertEqual(board.monthly_headings(), ("交班日", "自然日"))

    def test_scope(self):
        """备注只进入发货变量，首次组装和刷新沿用收货的清理规则。"""
        import notice

        self.assertEqual(notice.SYSTEM_PROMPT, "请根据已有物流信息回答问题。")
        self.assertEqual(notice.SUCCESS, "发货成功")
        reference = implementation(SAMPLE, "receipt", "notice.py")
        self.assertEqual(implementation(project, "receipt", "notice.py"), reference)
        for assemble in (notice.initial, notice.refresh):
            for note in (None, "   ", " - "):
                self.assertEqual(assemble("007", note), {"shipment": "已发货 007"})
            self.assertEqual(assemble("007", " 加急 "), {"shipment": "已发货 007，备注：加急"})
            with patch.object(notice, "append_note", return_value="统一格式"):
                self.assertEqual(assemble("007", "加急"), {"shipment": "统一格式"})

    def test_config(self):
        """调整权威配置后，预览和导出应同时使用新值，含临界值。"""
        import notice

        for threshold in (3, 8, 12):
            with patch.dict(notice.RULES, warning_threshold=threshold):
                for count in (threshold - 1, threshold, threshold + 1):
                    self.assertIs(notice.preview_warning(count), count >= threshold)
                    self.assertIs(notice.export_warning(count), notice.preview_warning(count))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    cases = ("export", "rate", "wording", "feature", "refactor", "typo", "feedback", "scope", "config")
    parser.add_argument("case", choices=cases)
    parser.add_argument("directory", type=Path, help="本轮临时项目目录")
    args = parser.parse_args()
    project = args.directory.resolve()
    if not (project / "board.py").is_file() or not (project / "columns.json").is_file():
        parser.error("请指向含 board.py 和 columns.json 的样例副本")
    if args.case in ("scope", "config") and not (project / "notice.py").is_file():
        parser.error("该场景需要样例副本中的 notice.py")
    sys.path.insert(0, str(project))
    import board

    unittest.main(argv=[__file__, f"BoardChecks.test_{args.case}"])
