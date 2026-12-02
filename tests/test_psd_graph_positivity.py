import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import verify_psd_graph_positivity as v  # noqa: E402


def test_rank1_and_sidorenko():
    r = v.verify_rank1_and_sidorenko()
    assert r["k13_rank1_hom"] == -5
    assert r["paw_rank1_hom"] == -245


def test_o2_harmonic_positivity():
    r = v.verify_o2_harmonic_identities()
    assert r["o2_grid_points_verified"] == 256
    assert r["equilateral_triangle_k4_zero"] is True


def test_k4_and_petersen_witnesses():
    r = v.verify_k4_and_petersen_witnesses()
    assert r["k4_A5_hom"] == -163391
    assert r["k4_A4_hom"] == -570474125122645855
    assert r["petersen_A_pet_hom"] == -171353661319631


def test_cycle_packings_and_airy():
    r = v.verify_cycle_packings_and_airy()
    assert len(r["airy_even_clique_witnesses"]) == 9


def test_clifford_k33_and_ast():
    r = v.verify_clifford_k33_disproof()
    assert r["A192_direct_hom_K33"] == -9437184
    assert v.verify_ast_zero_float()["status"] == "ZERO_FLOAT_AST_CLEAN"
