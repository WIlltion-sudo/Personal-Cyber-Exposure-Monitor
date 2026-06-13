def generate_recommendations(
        open_ports,
        weak_password,
        cve_count
):

    recommendations = []

    if len(open_ports) > 0:

        recommendations.append(
            "Review open ports and close unnecessary services."
        )

    if weak_password:

        recommendations.append(
            "Use stronger passwords."
        )

    if cve_count > 0:

        recommendations.append(
            "Update software to patch vulnerabilities."
        )

    return recommendations
