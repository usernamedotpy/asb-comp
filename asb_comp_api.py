#!/usr/bin/python3 

import requests
import json

response = requests.get("https://stats.nba.com/stats/teamdashboardbylastngames")

print(response)