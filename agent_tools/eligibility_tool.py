def check_eligibility(age, income):
    schemes = []

    
    if age is not None and age <= 30:
        schemes.append("Youth Skill Development Scheme")

    # Low-income schemes
    if income is not None and income <= 200000:
        schemes.append("Below Poverty Line Support Scheme")

    # Senior citizen schemes
    if age is not None and age >= 60:
        schemes.append("Senior Citizen Pension Scheme")

    # General fallback
    if not schemes:
        schemes.append("General Public Welfare Scheme")

    return schemes
