
# FinOpsFlow - Cloud Cost Intelligence Engine
# Initial Development Version

def calculate_cost(usage, rate):
    return usage * rate


def main():
    services = [
        {"name": "Compute", "usage": 120, "rate": 0.08},
        {"name": "Storage", "usage": 500, "rate": 0.02},
        {"name": "Database", "usage": 80, "rate": 0.10}
    ]

    total_cost = 0

    print("FINOPSFLOW - CLOUD COST REPORT")
    print("-" * 40)

    for service in services:
        cost = calculate_cost(
            service["usage"],
            service["rate"]
        )

        total_cost += cost

        print(f'{service["name"]}: ${cost:.2f}')

    print("-" * 40)
    print(f"Total Cloud Cost: ${total_cost:.2f}")


if __name__ == "__main__":
    main()
