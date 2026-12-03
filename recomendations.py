
def get_recommendations(password, analysis):
    recommendations = []

    if len(password) < 15:
        recommendations.append(
            "Use a longer password (15 or more characters)."
        )

    if not analysis["uppercase"]:
        recommendations.append(
            "Consider including uppercase letters."
        )

    if not analysis["lowercase"]:
        recommendations.append(
            "Include lowercase letters."
        )

    if not analysis["numbers"]:
        recommendations.append(
            "Consider including numbers."
        )

    if not analysis["special"]:
        recommendations.append(
            "Consider including special characters."
        )

    if analysis["score"] < 3:
        recommendations.append(
            "Avoid common words and predictable patterns."
        )

    if not recommendations:
        recommendations.append(
            "Good job! Continue using unique passwords "
            "for every account."
        )

    return recommendations
