"""Exercise both CLI output formats without a remote dataset or ML dependencies."""
import json
from pathlib import Path
import runpy
import sys
from types import ModuleType, SimpleNamespace

import h5py
import numpy as np
import pytest


@pytest.mark.parametrize("mhd", [True, False])
@pytest.mark.parametrize("partial", [False, True])
def test_snapshot_export(mhd, partial, tmp_path, monkeypatch):
    folder, entry = (("the_well_mhd", "run_helicity_scan") if mhd else
                     ("the_well_turbulence", "run_vortex_detection"))
    script = Path(__file__).resolve().parents[2]/"contrib"/folder/"scripts"/(entry+".py")
    names = ["magnetic_field_"+s for s in "xyz"] if mhd else []
    names.extend("velocity_"+s for s in ("xyz" if mhd else "xy"))

    class Fixture:
        def __init__(self, **kwargs):
            assert kwargs["n_steps_input"] == 1 and kwargs["n_steps_output"] == 0
            assert not kwargs["use_normalization"]
            self.metadata = SimpleNamespace(field_names={0: ["density"], 1: names, 2: []},
                                            boundary_condition_types=["PERIODIC"])

        def __len__(self):
            return 2

        def __getitem__(self, index):
            if index and partial:
                raise ValueError("missing frame")
            shape = (1, 12, 12, 12, 7) if mhd else (1, 12, 12, 3)
            a = np.zeros(shape)
            phase = 2*np.pi*np.arange(12)/12
            a[..., 1], a[..., 2] = np.cos(phase), -np.sin(phase)
            return {"input_fields": a}

    module = ModuleType("the_well.data")
    module.WellDataset = Fixture
    monkeypatch.setitem(sys.modules, "the_well", ModuleType("the_well"))
    monkeypatch.setitem(sys.modules, "the_well.data", module)
    monkeypatch.setattr(sys, "argv", [str(script), "--output-dir", str(tmp_path)])
    monkeypatch.setattr(sys, "path", sys.path.copy())
    if partial:
        with pytest.raises(SystemExit, match="incomplete"):
            runpy.run_path(str(script), run_name="__main__")
    else:
        runpy.run_path(str(script), run_name="__main__")
    summary = json.loads(next(tmp_path.glob("*.json")).read_text())
    assert summary["n_processed"] == 2 - int(partial)
    assert summary["failed_indices"] == ([1] if partial else [])
    with h5py.File(next(tmp_path.glob("*.h5"))) as fh:
        first = fh["snapshot_0000"].attrs
        if mhd:
            assert first["H_m"] == pytest.approx(12**4 / (2*np.pi))
            assert "Q_H" not in first
        else:
            assert first["mean_enstrophy"] > 0


@pytest.mark.parametrize("script_name", ["run_helicity_scan", "run_vortex_detection"])
@pytest.mark.parametrize("value", ["nan", "inf", "-1"])
def test_invalid_threshold_fails_before_opening_output(script_name, value, monkeypatch, capsys):
    root = Path(__file__).resolve().parents[2]
    script, = root.glob(f"contrib/*/scripts/{script_name}.py")
    monkeypatch.setattr(sys, "argv", [str(script), "--sigma-threshold", value])
    with pytest.raises(SystemExit) as exc:
        runpy.run_path(str(script), run_name="__main__")
    assert exc.value.code == 2
    assert "--sigma-threshold must be finite and nonnegative" in capsys.readouterr().err
