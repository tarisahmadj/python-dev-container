import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import module_a
import module_b


def test_module_a_run(capsys):
    module_a.run()
    captured = capsys.readouterr()
    assert "Modul A" in captured.out


def test_module_b_run(capsys):
    module_b.run()
    captured = capsys.readouterr()
    assert "Modul B" in captured.out
