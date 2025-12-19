def plan(memory):
    if not memory.get("age"):
        return "ASK_AGE"
    if not memory.get("income"):
        return "ASK_INCOME"
    if not memory.get("intent"):
        return "ASK_INTENT"
    return "CHECK_ELIGIBILITY"
