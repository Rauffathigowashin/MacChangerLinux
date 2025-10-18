import subprocess
import optparse
import re

def user_inputt_func():
    parse_object = optparse.OptionParser()
    parse_object.add_option("-i","--interface",dest="interface",help="change interface")
    parse_object.add_option("-m","--mac",dest="mac_address",help="change mac")
    return parse_object.parse_args()

def mac_changer(user_interface,user_mac_address):
    subprocess.call(["ifconfig",user_interface,"down"])
    subprocess.call(["ifconfig",user_interface,"hw","ether",user_mac_address])
    subprocess.call(["ifconfig",user_interface,"up"])

def control_process(interface):
    ifconfig = subprocess.check_output(["ifconfig",interface])
    new_mac = re.search(r"\w\w:\w\w:\w\w:\w\w:\w\w:\w\w", str(ifconfig.decode())).group(0)
    if new_mac:
        return new_mac
    else:
        return None
print("Mac changer started....")
(user_input,arguments) = user_inputt_func()
mac_changer(user_input.interface,user_input.mac_address)
finalized_mac = control_process(user_input.interface)

if finalized_mac == user_input.mac_address:
    print("Mac changer completed successfully")
    print(f"Your new mac address is {finalized_mac}")
else:
    print("Error ocured")