import re

def normalize_payer(payer_name: str) -> str:
    text = payer_name.upper()

    if "WELLPOINT" in text:
        return "Wellpoint"
    if "AETNA" in text:
        return "Aetna"
    if "AARP" in text:
        return "AARP Medicare Complete"
    if "UNITEDHEALTHCARE" in text or "UHC" in text:
        return "UnitedHealthcare"
    if "CIGNA" in text:
        return "Cigna"
    if "HUMANA" in text:
        return "Humana"

    return payer_name.title()


def normalize_clean_plan(plan_text: str, clean_payer: str) -> str:
    text = plan_text.upper()

    if clean_payer == "Wellpoint":
        if "FULL DUAL" in text:
            return "Wellpoint Full Dual Advantage"
        if "CHRONIC" in text:
            return "Wellpoint Chronic Care"
        return "Wellpoint Medicare Plan"

    if clean_payer == "Aetna":
        if "DUAL" in text:
            return "Aetna Medicare Dual"
        if "FREEDOM" in text:
            return "Aetna Medicare Freedom"
        if "CHOICE" in text:
            return "Aetna Medicare Choice"
        return "Aetna Medicare Plan"

    if clean_payer == "AARP Medicare Complete":
        if "ESSENTIAL" in text:
            return "AARP Medicare Advantage Essentials"
        if "PATRIOT" in text:
            return "AARP Medicare Advantage Patriot"
        return "AARP Medicare Advantage"

    # fallback
    cleaned = re.sub(r"\([^)]*\)", "", plan_text)
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned.strip().title()


def rule_engine(plan_text: str):
    text = plan_text.upper()

    # PLAN TYPE
    if "D-SNP" in text or ("DUAL" in text and "SNP" in text):
        plan_type = "HMO D-SNP"
    elif "PPO" in text:
        plan_type = "PPO"
    elif "HMO" in text:
        plan_type = "HMO"
    elif "INDEMNITY" in text:
        plan_type = "INDEMNITY"
    else:
        plan_type = None

    # LINE OF BUSINESS (PRIORITY ORDER)
    if any(k in text for k in [
        "FULL DUAL",
        "DUAL",
        "D-SNP",
        "STAR",
        "STAR PLUS",
        "STARPLUS",
        "CHIP",
        "MEDICAID"
    ]):
        lob = "Medicaid"
    elif "MEDICARE" in text:
        lob = "Medicare"
    elif "EXCHANGE" in text:
        lob = "Exchange"
    else:
        lob = "Commercial"   # ✅ FIX

    return plan_type, lob
