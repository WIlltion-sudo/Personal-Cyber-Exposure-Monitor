from system_info import get_system_info
from port_scanner import scan_ports
from weak_password_check import check_password
from cve_lookup import get_cve_count
from score_engine import calculate_score, risk_level
from recommendations import generate_recommendations
from history_tracker import save_history


def main():

    print("\n" + "=" * 50)
    print("PERSONAL CYBER EXPOSURE MONITOR")
    print("=" * 50)

    # --------------------------------------------------
    # SYSTEM INFORMATION
    # --------------------------------------------------

    print("\n[1] Collecting System Information...\n")

    system_info = get_system_info()

    print("Operating System :", system_info["system"])
    print("OS Release       :", system_info["release"])
    print("CPU Cores        :", system_info["cpu_cores"])
    print("RAM (Bytes)      :", system_info["ram"])

    # --------------------------------------------------
    # PORT SCANNING
    # --------------------------------------------------

    print("\n[2] Scanning Local Ports...\n")

    open_ports = scan_ports()

    if len(open_ports) == 0:
        print("No open ports detected.")
    else:
        print("Open Ports Found:")
        print(open_ports)

    # --------------------------------------------------
    # PASSWORD CHECK
    # --------------------------------------------------

    print("\n[3] Weak Password Check\n")

    password = input(
        "Enter a TEST password (demo only): "
    )

    weak_password = check_password(password)

    if weak_password:
        print("WARNING: Weak password detected.")
    else:
        print("Password looks stronger.")

    # --------------------------------------------------
    # CVE LOOKUP
    # --------------------------------------------------

    print("\n[4] CVE Lookup\n")

    software_name = input(
        "Enter software name (example: firefox): "
    )

    cve_count = get_cve_count(
        software_name
    )

    print(
        f"Found approximately {cve_count} CVE results."
    )

    # --------------------------------------------------
    # SCORE CALCULATION
    # --------------------------------------------------

    print("\n[5] Calculating Cyber Exposure Score...\n")

    score = calculate_score(
        len(open_ports),
        weak_password,
        cve_count
    )

    print(f"Cyber Exposure Score: {score}/100")

    risk = risk_level(score)

    print(f"Risk Level: {risk}")

    # --------------------------------------------------
    # RECOMMENDATIONS
    # --------------------------------------------------

    print("\n[6] Security Recommendations\n")

    recommendations = generate_recommendations(
        open_ports,
        weak_password,
        cve_count
    )

    if recommendations:

        for recommendation in recommendations:
            print(f"- {recommendation}")

    else:
        print(
            "No major recommendations."
        )

    # --------------------------------------------------
    # SAVE HISTORY
    # --------------------------------------------------

    print("\n[7] Saving Scan History...\n")

    save_history(score)

    print("History saved successfully.")

    # --------------------------------------------------
    # FINAL REPORT
    # --------------------------------------------------

    print("\n" + "=" * 50)
    print("SCAN COMPLETED")
    print("=" * 50)

    print(f"Open Ports : {len(open_ports)}")
    print(f"Weak Password : {weak_password}")
    print(f"CVE Results : {cve_count}")
    print(f"Exposure Score : {score}")
    print(f"Risk Level : {risk}")

    print("\nThank you for using")
    print("Personal Cyber Exposure Monitor")


if __name__ == "__main__":
    main()
