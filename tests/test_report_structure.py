"""Reading-order structure of a report: BLUF, ranked key judgments, sections, appendices."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import report_structure as rs  # noqa: E402

DOC = """
<h2>BLUF</h2><p>Conclusão curta.</p>
<h2>Julgamentos-chave</h2>
<table><thead><tr><th>#</th><th>Julgamento</th><th>Probabilidade</th><th>Confiança</th><th>Base</th></tr></thead>
<tbody>
<tr><td>J1</td><td>Primeiro</td><td>provável</td><td>moderada</td><td>a</td></tr>
<tr><td>J2</td><td>Segundo</td><td>quase certo</td><td>alta</td><td>b</td></tr>
<tr><td>J3</td><td>Terceiro</td><td>provável</td><td>alta</td><td>c</td></tr>
</tbody></table>
<h2>01 Panorama</h2><p>Texto.</p><h3>Sub</h3><p>x</p>
<h2>Apêndice A — IOCs</h2>
<table><tbody>""" + "".join(f"<tr><td>{i}</td></tr>" for i in range(30)) + """</tbody></table>
"""


class StructureTest(unittest.TestCase):
    def setUp(self):
        self.s = rs.structure(DOC)

    def test_bluf_is_lifted_out(self):
        self.assertIn("Conclusão curta", self.s["bluf"])

    def test_judgments_are_ranked_by_probability_then_confidence(self):
        ids = [k["id"] for k in self.s["kj"]]
        self.assertEqual(ids, ["J2", "J3", "J1"])
        self.assertEqual([k["rank"] for k in self.s["kj"]], [1, 2, 3])

    def test_sections_and_appendices_are_split(self):
        self.assertEqual([x["title"] for x in self.s["sections"]], ["Panorama"])
        self.assertEqual(len(self.s["appendices"]), 1)
        self.assertEqual(self.s["appendices"][0]["rows"], 30)

    def test_probability_words(self):
        self.assertEqual(rs.probability("muito provável")["key"], "very-likely")
        self.assertEqual(rs.confidence("Alta"), "high")

    def test_product_of(self):
        self.assertEqual(rs.product_of("reports/alerts/x.md", "report", "x", {}), "alert")
        self.assertEqual(rs.product_of("reports/intel/x.md", "intel", "x", {}), "intel")


if __name__ == "__main__":
    unittest.main()
