import pytest
from src.manager import Manager
from src.models import Parameters


def test_tenants_total_due_matches_apartment_costs():
    manager = Manager(Parameters())

   
    apartment_costs = manager.get_apartment_costs('apart-polanka', 2025, 1)
    apartment_settlement = manager.get_settlement('apart-polanka', 2025, 1)

    assert apartment_settlement is not None
    assert apartment_settlement.total_due_pln == pytest.approx(apartment_costs)

    
    tenants_settlements = manager.create_tenants_settlements(apartment_settlement)
    assert tenants_settlements is not None
    assert len(tenants_settlements) > 0

    
    total_tenants_due = sum(ts.total_due_pln for ts in tenants_settlements)
    assert total_tenants_due == pytest.approx(apartment_costs)

def test_get_tax_calculation():
    manager = Manager(Parameters())

    tax_jan_2025 = manager.get_tax(2025, 1, 0.085)
    assert tax_jan_2025 == 638

    tax_no_transfers = manager.get_tax(2024, 1, 0.085)
    assert tax_no_transfers == 0

    with pytest.raises(ValueError):
        manager.get_tax(2025, 13, 0.085)