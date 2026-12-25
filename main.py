"""
Project: TAKASHIELD-FINSEC v2.0 | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.fintech_fraud_engine import TakaShieldEnterpriseEngine

if __name__ == "__main__":
    eng = TakaShieldEnterpriseEngine()
    audit = eng.evaluate_all_security_layers(65000, 3, 5, 28, True, 84)
    print("SECURITY AUDIT:", audit)
    print("URL SCANNER:", eng.scan_phishing_url("http://bkash-eid-bonus-claim.xyz"))
    print("BFIU RECEIPT:", eng.generate_bfiu_quantum_receipt("TXN-BD-8841", 65000, audit["composite_risk"]))
