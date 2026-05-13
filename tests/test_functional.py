from src.manager import Manager
from src.models import Parameters

def test_financial_integrity_of_settlements():
    parameters = Parameters()
    manager = Manager(parameters)
    year = 2025
    month = 1

    for apartment_key in manager.apartments.keys():
        
        apartment_settlement = manager.get_settlement(apartment_key, year, month)
        if apartment_settlement is None or apartment_settlement.total_due_pln == 0:
            continue

        tenant_settlements = manager.create_tenants_settlements(apartment_settlement)
        if not tenant_settlements:
            continue

        total_tenants_due = sum(settlement.total_due_pln for settlement in tenant_settlements)
        assert total_tenants_due == apartment_settlement.total_due_pln
        
def test_get_tax_calculation():
    parameters = Parameters()
    manager = Manager(parameters)
    year = 2024 
    month = 1
    tax_rate = 0.085 
    
    tax_amount = manager.get_tax(year, month, tax_rate)
    
    assert isinstance(tax_amount, int)
    assert tax_amount >= 0

def test_annual_report_aggregates_correctly():
    parameters = Parameters()
    manager = Manager(parameters)
    year = 2024
    
    report = manager.get_annual_report(year)
    
    assert isinstance(report, dict)
    assert "incomes" in report
    assert "costs" in report
    assert "balance" in report
    
    expected_balance = report["incomes"] - report["costs"]
    assert report["balance"] == expected_balance