import sys
from pathlib import Path
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'repro'/'src'))
from run_sgrot import main

@pytest.fixture(scope='session')
def out(tmp_path_factory): return main(tmp_path_factory.mktemp('r')/'summary.json')
def test_all_five_group_families(out): assert [r['group'] for r in out['groups']] == ['Z','D','T','O','I']
def test_all_row_orbits_recovered(out): assert all(r['orbit_recovery']['row_partition_exact'] for r in out['groups'])
def test_all_column_orbits_recovered(out): assert all(r['orbit_recovery']['column_partition_exact'] for r in out['groups'])
def test_all_block_algebras_recovered(out): assert out['claim_1']['all_block_algebras_recovered']
@pytest.mark.parametrize('i',range(5))
def test_lot_preserves_optimum(out,i): assert out['groups'][i]['lot']['objective_abs_error'] < 1e-12
@pytest.mark.parametrize('i',range(5))
def test_erot_preserves_optimum(out,i): assert out['groups'][i]['erot']['objective_abs_error'] < 1e-11
def test_erot_unique_plans_match(out): assert out['claim_2']['max_erot_plan_fro_error'] < 1e-11
def test_all_reconstructed_marginals(out):
    assert max(max(r['lot']['row_marginal_max_error'],r['lot']['column_marginal_max_error'],r['erot']['row_marginal_max_error'],r['erot']['column_marginal_max_error']) for r in out['groups']) < 1e-11
def test_expected_reduction_factors(out): assert out['claim_2']['variable_reduction_factors'] == {'Z':49.0,'D':64.0,'T':144.0,'O':576.0,'I':3600.0}
def test_point_perturbation_control(out): assert out['negative_controls']['point_perturbation_rejected']
def test_random_cost_control(out): assert out['negative_controls']['random_cost_rejected']
def test_noninvariant_marginal_control(out): assert out['negative_controls']['noninvariant_marginal_detected']
