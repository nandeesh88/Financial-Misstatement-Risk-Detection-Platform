
def assess_risk(pm, at, lev):
    risk = 0
    if pm > 0.45 or pm < 0.05:
        risk += 1
    if at > 3:
        risk += 1
    if lev > 0.7:
        risk += 1

    if risk >= 2:
        return "High Risk"
    elif risk == 1:
        return "Medium Risk"
    else:
        return "Low Risk"
