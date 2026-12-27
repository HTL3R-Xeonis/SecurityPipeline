from pathlib import Path
import pandas as pd
from pybatfish.client.session import Session

# to make sure that the whole table is visible
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

# setting up the connection -> batfish server
batfish = Session(host="localhost")
# creating a network - similar to a working space
batfish.set_network('bf_test')
# the path to the directory (dynamic calculated) containing the snapshots
SNAPSHOT_DIR = str(Path(__file__).parents[2] / "snapshots" / "test")
# uploading the snapshot directory, all the uploaded data is used to build the internal model
# name = modifiable; overwrite = True --> overwrite snapshot if there already is one exiting with that name
batfish.init_snapshot(SNAPSHOT_DIR, name='discovered-test', overwrite=True)
print(batfish.q.userProvidedLayer1Edges().answer().frame())

# to verify the configs / issues
print("--------------initialization-issues--------------")
result_init = batfish.q.initIssues().answer().frame()
print(result_init, end="\n\n")

# batfish may ignore certain configuration lines
# answer() --> json format; frame() --> pandas dataframe
print("------------------parse-status-------------------")
parse_status = batfish.q.fileParseStatus().answer().frame()
print(parse_status, end="\n\n")
print("----------parse-warnings")
print(batfish.q.parseWarning().answer().frame(), end="\n\n")

# searches for references to structures that are nowhere defined
print("---------------undefined-references--------------")
undef_references = batfish.q.undefinedReferences().answer().frame()
print(undef_references, end="\n\n")

# recognized devices
print("-----------------node-recognition----------------")
node_properties = batfish.q.nodeProperties(properties="Configuration_Format").answer().frame()
print(node_properties, end="\n\n")

# displays interface properties
print("---------------interface-properties--------------")
int_properties = batfish.q.interfaceProperties(properties="Primary_Address").answer().frame()
print(int_properties, end="\n\n")

# mtu's of all interfaces
print("-----------------------MTU-----------------------")
mtu = batfish.q.interfaceProperties(properties="MTU").answer().frame()
print(mtu, end="\n\n")
