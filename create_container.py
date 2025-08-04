import os,sys
import string
from optparse import OptionParser
import glob
import json
import subprocess

__version__="1.0"
__status__ = "Dev"



###############################
def main():

    config_obj = json.load(open("conf/config.json"))
    image_name = config_obj["image_name"]
    container_name = config_obj["container_name"]
    data_dir = config_obj["data_dir"]
   
    cmd_list = []
    cmd = "docker create --name %s " % (container_name)
    cmd += " -v /var/run/docker.sock:/var/run/docker.sock -v /usr/bin/docker:/usr/bin/docker "
    cmd += " -v %s:%s %s " % (data_dir, data_dir, image_name)
    cmd_list.append(cmd)
    for cmd in cmd_list:
        x = subprocess.getoutput(cmd)
        print (cmd)       





if __name__ == '__main__':
    main()
