import json
import os
import sys

def merge_polarsteps_interactive():
    print("Polarsteps Location Merger")
    print("--------------------------")
    
    file_a_path = input("Enter the path for the Joint Trip JSON (File A): ").strip()
    if not os.path.isfile(file_a_path):
        print("Error: Joint Trip file not found.")
        sys.exit(1)

    file_b_path = input("Enter the path for the Solo Trip JSON (File B): ").strip()
    if not os.path.isfile(file_b_path):
        print("Error: Solo Trip file not found.")
        sys.exit(1)

    output_path = input("Enter the name for the output file (default: merged_locations.json): ").strip()
    if not output_path:
        output_path = "merged_locations.json"
        
    if os.path.exists(output_path):
        overwrite = input(f"'{output_path}' already exists. Overwrite? (y/n): ").strip().lower()
        if overwrite != 'y':
            print("Operation cancelled. Existing data preserved.")
            sys.exit(0)

    try:
        with open(file_a_path, 'r') as f:
            data_a = json.load(f).get("locations", [])
            
        with open(file_b_path, 'r') as f:
            data_b = json.load(f).get("locations", [])

        if not data_b:
            print("The solo trip file contains no locations. Exiting.")
            sys.exit(1)

        start_time_b = min(point["time"] for point in data_b)
        
        filtered_a = [point for point in data_a if point["time"] < start_time_b]
        
        merged_path = filtered_a + data_b
        merged_path.sort(key=lambda x: x["time"])
        
        with open(output_path, 'w') as f:
            json.dump({"locations": merged_path}, f, indent=2)
            
        print("\nMerge successful.")
        print(f"Points retained from joint trip: {len(filtered_a)}")
        print(f"Points added from solo trip: {len(data_b)}")
        print(f"Total points in new file: {len(merged_path)}")

    except json.JSONDecodeError:
        print("Error: One or both files are not valid JSON.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    merge_polarsteps_interactive()