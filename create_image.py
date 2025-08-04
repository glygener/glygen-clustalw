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

    cmd_list = []
    cmd_list.append("docker build --network=host -t %s ." % (image_name))
    for cmd in cmd_list:
        x = subprocess.getoutput(cmd)
        print (x)        



if __name__ == '__main__':
    main()
