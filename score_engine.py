def calculate_score(open_ports_count,
                    weak_password_found,
                    cve_count):

    score = 100

    score -= open_ports_count * 5

    if weak_password_found:
        score -= 20

    score -= min(cve_count, 5) * 2

    if score < 0:
        score = 0

    return score


def risk_level(score):

    if score >= 80:
        return "LOW"

    elif score >= 50:
        return "MEDIUM"

    else:
        return "HIGH"
