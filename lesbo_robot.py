#!/usr/bin/env python
# -*- coding: utf-8 -*-

import threading
import sys
import string
import re
import time
import os
import signal
import errno
import resource
import urllib
import random
import datetime
import pycurl
import hashlib
import socket
import subprocess
import math

# AMANDA SEYFRIED

# A2M, PORN, LESBIAN, ANAL, GIRL, TITS, BOOBS, DILDO, FACIAL, BJ, BLOWJOB, DP, CUMSWAP, WOMAN, COSPLAY

g_debug = False

if ( __name__ == '__main__' ):
	
	print ('LESBO ROBOT')
	
	if ( len(sys.argv) > 1 ):
		
		if ( __file__ != None ):
			try:
				os.chdir(os.path.dirname(__file__))
				print ('Change working directory: ' + os.getcwd())
			except:
				pass
						
		for i in range(0,len(sys.argv)):
			
			if ( sys.argv[i] == '--debug' ):
				g_debug = True
				
