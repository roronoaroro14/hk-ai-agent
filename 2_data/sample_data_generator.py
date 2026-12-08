import json
import random
from datetime import datetime, timedelta

def generate_sample_corporate_credit():
    """Generates sample financial statement data for corporate credit assessment (Scenario 1)."""
    companies = [
        {"company_id": "HK-CORP-98765", "name": "Asia Apex Logistics Ltd.", "revenue": 120000000.0, "ebitda": 18500000.0, "total_assets": 95000000.0, "total_liabilities": 42000000.0, "cash": 12500000.0, "short_term_debt": 8000000.0, "long_term_debt": 15000000.0, "interest_expense": 2100000.0},
        {"company_id": "HK-CORP-11223", "name": "Victoria Harbor Tech Solutions", "revenue": 45000000.0, "ebitda": 9200000.0, "total_assets": 38000000.0, "total_liabilities": 12000000.0, "cash": 15000000.0, "short_term_debt": 2000000.0, "long_term_debt": 3000000.0, "interest_expense": 500000.0},
        {"company_id": "HK-CORP-55441", "name": "Kowloon Textiles & Garments", "revenue": 85000000.0, "ebitda": 6100000.0, "total_assets": 70000000.0, "total_liabilities": 52000000.0, "cash": 4000000.0, "short_term_debt": 22000000.0, "long_term_debt": 10000000.0, "interest_expense": 4500000.0}
    ]
    return companies

def generate_sample_aml_transactions(num_normal=485, num_suspicious=15):
    """Generates 500 transactions including normal operations and 15 AML red flags (layering/smurfing)."""
    transactions = []
    base_time = datetime(2026, 11, 1, 9, 0, 0)
    
    # Generate normal transactions
    for i in range(num_normal):
        tx_time = base_time + timedelta(hours=random.randint(1, 720), minutes=random.randint(0, 59))
        amount = round(random.uniform(10000.0, 350000.0), 2)
        direction = random.choice(["INFLOW", "OUTFLOW"])
        transactions.append({
            "tx_id": f"TX-NORM-{1000+i}",
            "timestamp": tx_time.isoformat() + "Z",
            "amount_hkd": amount,
            "direction": direction,
            "counterparty": f"Supplier/Client {random.randint(1, 100)} (HK)",
            "counterparty_bank": "Standard Chartered HK",
            "is_suspicious_ground_truth": False
        })
        
    # Generate suspicious AML transactions (smurfing/layering just below HK$ 5M, rapid outflow)
    for i in range(num_suspicious):
        tx_time = base_time + timedelta(days=random.randint(25, 30), hours=random.randint(0, 10), minutes=random.randint(0, 59))
        amount = round(random.uniform(4800000.0, 4999999.0), 2) # Smurfing below 5M limit
        transactions.append({
            "tx_id": f"TX-SUSP-{9000+i}",
            "timestamp": tx_time.isoformat() + "Z",
            "amount_hkd": amount,
            "direction": "INFLOW" if i % 2 == 0 else "OUTFLOW",
            "counterparty": f"Offshore Shell Entity {chr(65+i)} (Cayman/BVI)",
            "counterparty_bank": "Global Trust Offshore Bank",
            "is_suspicious_ground_truth": True
        })
        
    return transactions

if __name__ == "__main__":
    corp_data = generate_sample_corporate_credit()
    aml_data = generate_sample_aml_transactions()
    
    with open("2_data/processed/sample_corporate_credit.json", "w", encoding="utf-8") as f:
        json.dump(corp_data, f, indent=2)
        
    with open("2_data/processed/sample_aml_transactions.json", "w", encoding="utf-8") as f:
        json.dump(aml_data, f, indent=2)
        
    print("Generated sample corporate credit and AML transactions successfully in 2_data/processed/")
