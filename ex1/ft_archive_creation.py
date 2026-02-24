#!/usr/bin/env python3


def ft_ancient_text() -> None:
    print("\n=== CYBER ARCHIVES - PRESERVATION SYSTEM ===\n")
    write_file: str = "new_discovery.txt"
    read_file: str = "standard_archive.txt"
    print("Initializing new storage unit: new_discovery.txt")
    print("Storage unit created successfully...\n")
    try:
        with open(read_file, "r") as o, open(write_file, "w") as d:
            print("Inscribing preservation data...")
            for line in o:
                print(line.rstrip("\n"))
                d.write(line)
        print("\nData inscription complete. Storage unit sealed.")
        print(f"Archive ’{write_file}’ ready for long-term preservation.")
    except FileNotFoundError as er:
        print(er)


if __name__ == "__main__":
    ft_ancient_text()
