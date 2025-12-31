import re

# ---------------------------------------------------
# Normalize payer name
# ---------------------------------------------------
def normalize_payer(payer_name: str) -> str:
    text = payer_name.upper().strip()

    if "WELLPOINT" in text:
        return "Wellpoint"
    if "AETNA" in text:
        return "Aetna"
    if "AARP" in text:
        return "AARP Medicare Complete"
    if "UNITEDHEALTHCARE" in text or "UHC" in text or "UMR" in text:
        return "UnitedHealthcare"
    if "CIGNA" in text:
        return "Cigna"
    if "HUMANA" in text:
        return "Humana"

    return payer_name.title()


# ---------------------------------------------------
# Normalize clean plan name
# ---------------------------------------------------
def normalize_clean_plan(plan_text: str, clean_payer: str) -> str:
    text = plan_text.upper().strip()

    # WELLPOINT
    if clean_payer == "Wellpoint":
        if "FULL DUAL" in text:
            return "Wellpoint Full Dual Advantage"
        if "CHRONIC" in text:
            return "Wellpoint Chronic Care"
        if "STAR" in text:
            return "Wellpoint STAR+PLUS"
        return "Wellpoint Medicare Plan"

    # AETNA
    if clean_payer == "Aetna":
        if "OPEN ACCESS" in text or text.endswith(" MC"):
            return "Aetna Open Access"
        if "DUAL" in text:
            return "Aetna Medicare Dual"
        if "FREEDOM" in text:
            return "Aetna Medicare Freedom"
        if "CHOICE" in text:
            return "Aetna Medicare Choice"
        return "Aetna Medicare Plan"

    # AARP
    if clean_payer == "AARP Medicare Complete":
        if "ESSENTIAL" in text:
            return "AARP Medicare Advantage Essentials"
        if "PATRIOT" in text:
            return "AARP Medicare Advantage Patriot"
        return "AARP Medicare Advantage"

    # Fallback
    cleaned = re.sub(r"\([^)]*\)", "", plan_text)
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned.strip().title()


# ---------------------------------------------------
# Rule Engine (Plan Type + LOB)
# ---------------------------------------------------
def rule_engine(plan_text: str):
    text = plan_text.upper().strip()

    # 🔴 HARD STOP: Network / Tier / Status indicators
    if (
        "IN-NETWORK" in text
        or "OUT-OF-NETWORK" in text
        or text.startswith(("P -", "N -", "1 -", "2 -", "3 -"))
        or "TIER" in text
    ):
        return {
            "plan_type": "Other",
            "lob": "Other",
            "source": "rule",
            "reason": "network_or_tier_indicator"
        }

    # 🔴 STAR / Medicaid
    if any(k in text for k in ["STAR", "STAR+PLUS", "STAR PLUS", "TITLE 19", "MCAID"]):
        return {
            "plan_type": "HMO",
            "lob": "Medicaid",
            "source": "rule",
            "reason": "medicaid_star_program"
        }

    # 🔴 OPEN ACCESS (Commercial)
    if "OPEN ACCESS" in text or text.endswith(" MC"):
        return {
            "plan_type": "PPO",
            "lob": "Commercial",
            "source": "rule",
            "reason": "open_access_detected"
        }

    # ❌ No rule matched
    return None
