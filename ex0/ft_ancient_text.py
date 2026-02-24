#!/usr/bin/env python3
"""Storage file."""


def ft_ancient_text() -> None:
    """Storage file."""
    file: str = "./ancient_fragment.txt"
    print("\n=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===\n")
    try:
        print(f"Accessing Storage Vault: {file.split("/", 1)[-1]}")
        f = open(file)
        print("Connection established...")
        print("\nRECOVERED DATA:")
        for d in f.read().split("\n"):
            print(f"{d}")
        f.close()
        print("\nData recovery complete. Storage unit disconnected.")
    except FileNotFoundError:
        print("ERROR: Storage vault not found. Run data generator first.")


if __name__ == "__main__":
    ft_ancient_text()
