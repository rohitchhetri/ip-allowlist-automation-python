def update_allowlist(file_path, remove_ips):
    with open(file_path, "r") as file:
        allowlist = file.read().splitlines()

    updated_list = [ip for ip in allowlist if ip not in remove_ips]

    with open(file_path, "w") as file:
        for ip in updated_list:
            file.write(ip + "\n")


if __name__ == "__main__":
    remove_list = ["192.168.1.10", "10.0.0.5"]
    update_allowlist("allowlist.txt", remove_list)
