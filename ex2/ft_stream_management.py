#!/usr/bin/env python3
"""Separate channels for standard data and alerts."""
import sys


def ft_stream_management() -> None:
    """Separate channels for standard data and alerts."""
    sys.stdout.write("\n=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")
    sys.stdout.write("Input Stream active. Enter archivist ID: ")
    archiviste_ID = input()
    sys.stdout.write("Input Stream active. Enter status report: ")
    status = input()
    sys.stdout.write(
        f"\n[STANDARD] Archive status from {archiviste_ID}:"
        f"{status}\n"
    )
    sys.stderr.write(
        "[ALERT] System diagnostic: "
        "Communication channels verified\n"
    )
    sys.stdout.write("[STANDARD] Data transmission complete\n")
    print("\nThree-channel communication test successful.")


if __name__ == "__main__":
    ft_stream_management()
