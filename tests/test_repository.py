import csv
import json
import unittest
from pathlib import Path


import utils.transport
import utils.session
ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "train.csv"
NOTEBOOK_FILE = ROOT / "titanic_eda.ipynb"


class RepositoryTests(unittest.TestCase):
    def test_titanic_csv_has_expected_shape_and_columns(self):
        with DATA_FILE.open(newline="", encoding="utf-8") as data_file:
            reader = csv.DictReader(data_file)
            rows = list(reader)

        self.assertEqual(len(rows), 891)
        self.assertEqual(
            reader.fieldnames,
            [
                "PassengerId",
                "Survived",
                "Pclass",
                "Name",
                "Sex",
                "Age",
                "SibSp",
                "Parch",
                "Ticket",
                "Fare",
                "Cabin",
                "Embarked",
            ],
        )

    def test_notebook_is_valid_and_uses_repository_data(self):
        notebook = json.loads(NOTEBOOK_FILE.read_text(encoding="utf-8"))

        self.assertEqual(notebook["nbformat"], 4)
        self.assertTrue(notebook["cells"])
        source = "\n".join(
            "".join(cell.get("source", []))
            for cell in notebook["cells"]
            if cell["cell_type"] == "code"
        )
        self.assertIn("pd.read_csv('train.csv')", source)


if __name__ == "__main__":
    unittest.main()
