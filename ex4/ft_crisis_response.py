#!/usr/bin/nve python3


def ft_crisis_response(file) -> None:
    """Implement secure file operations."""
    try:
        print(f"CRISIS ALERT: Attempting access to ’{file}’...")
        with open(file, "r") as f:
            content = f.read()
            print("SUCCES: Archive recovered -", content.strip())
            print("STATUS: Normal operations resumed\n")
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable\n")
    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained\n")
    except Exception:
        print("RESPONSE: Unexpected system anomaly")
        print("STATUS: Crisis handled, system stable\n")


if __name__ == "__main__":
    print("\n=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")
    ft_crisis_response("standard_archive.txt")
    ft_crisis_response("corrupted_archive.txt")
    ft_crisis_response("security_protocols.txt")
    print("\nAll crisis scenarios handled successfully. Archives secure.\n")
