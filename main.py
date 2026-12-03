
from getpass import getpass
from password_analyzer import analyze_password
from recommendations import get_recommendations


def main():
    print("=" * 45)
    print("       PASSWORD STRENGTH CHECKER")
    print("=" * 45)

    password = getpass("\nEnter your password: ")

    analysis = analyze_password(password)

    print("\nPASSWORD ANALYSIS")
    print("-" * 45)

    print(f"Password Length: {analysis['length']}")
    print(f"Uppercase Letters: {analysis['uppercase']}")
    print(f"Lowercase Letters: {analysis['lowercase']}")
    print(f"Numbers: {analysis['numbers']}")
    print(f"Special Characters: {analysis['special']}")

    print("\nSTRENGTH RESULTS")
    print("-" * 45)

    print(f"Score: {analysis['score']}/4")
    print(f"Strength: {analysis['strength']}")

    if analysis["feedback"]:
        print(f"Warning: {analysis['feedback']}")

    recommendations = get_recommendations(
        password, analysis
    )

    print("\nRECOMMENDATIONS")
    print("-" * 45)

    for recommendation in recommendations:
        print(f"- {recommendation}")

    print("\n" + "=" * 45)
    print("          ANALYSIS COMPLETE")
    print("=" * 45)


if __name__ == "__main__":
    main()
