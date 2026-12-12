import json
import csv

def generate_report(servers, filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Name", "Environment", "Status", "CPU", "Owner"
        ])

        for server in servers:
            writer.writerow([
                server["name"],
                server["env"],
                server["status"],
                server["cpu"],
                server["tags"].get("owner", "Not assigned")
            ])

def load_servers(filename):
    try:
        with open(filename, 'r') as file:
            servers = json.load(file)
        return servers
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return None
    except json.JSONDecodeError:
        print(f"Error: The file '{filename}' is not a valid JSON file.")
        return None
    
def count_status(servers):
    running = 0
    stopped = 0
    for server in servers:
        if server["status"] == "running":
            running += 1
        elif server["status"] == "stopped":
            stopped += 1
    total = len(servers)
    return total, running, stopped

def find_high_cpu(servers):
    high_cpu = []
    for server in servers:
        if server["cpu"] >= 80:
            high_cpu.append(server["name"])
    return high_cpu

def find_missing_owner(servers):
    missing_owner = []
    for server in servers:
        if not server["tags"].get("owner"):
            missing_owner.append(server["name"])
    return missing_owner

def main():
    servers = load_servers("servers.json")

    if servers is None:
        print("Report generation aborted.")
        return

    total_server, running_server, stopped_server = count_status(servers)
    high_cpu_servers = find_high_cpu(servers)
    missing_owner_servers = find_missing_owner(servers)

    print(f"Total servers: {total_server}")
    print(f"Running servers: {running_server}")
    print(f"Stopped servers: {stopped_server}")
    print(f"High CPU servers: {', '.join(high_cpu_servers)}")
    print(f"Missing owner tags: {', '.join(missing_owner_servers)}")


    generate_report(servers, "report.csv")
    print("CSV report generated successfully.")

if __name__ == "__main__":
    main()