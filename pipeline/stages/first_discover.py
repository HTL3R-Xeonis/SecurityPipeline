import json
from pathlib import Path
from netmiko import ConnectHandler
import requests

path_root = Path(__file__).parent.resolve().parents[1]

snapshot = path_root / "snapshots" / "test" / "configs"
snapshot.mkdir(parents=True, exist_ok=True)

# dislocated credentials & dynamic path
with open(path_root / "config.local.json") as f:
    config = json.load(f)

project_id = "2f7b59b2-2f09-4e10-a8fe-bcec36c1d27c"

# querying the gns3 api
resp_gns_api = requests.get("http://127.0.0.1:3080/v2/projects/" + project_id + "/nodes",
                            auth=(config["user"], config["password"]))
# print(resp.status_code)
# print(resp_gns_api.text)

for node in resp_gns_api.json():
    if node["console"]:
        # print(node["name"], node["console_host"], node["console"])

        connection = ConnectHandler(
            device_type="cisco_ios_telnet",
            host=node["console_host"],
            port=node["console"],
            global_delay_factor=4,  # to extend internal waiting time (times 4)
        )

        connection.enable()
        connection.send_command("terminal length 0")
        output = connection.send_command("show running-config")
        print(output)
        connection.disconnect()

        (snapshot / node["name"]).write_text(output)
        # print(node["name"], "-", len(output), "Zeichen geholt", end="\n\n")
