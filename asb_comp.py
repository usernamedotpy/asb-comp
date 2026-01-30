#!/usr/bin/python3

# TODO: 
#   - P1: Fix JSON to store the data nicely so that it can be worked on.
#   - Complete the get_data function.
#   - 

import requests
import bs4
import pandas as pd
import json 
from io import StringIO

teams = [
    "BOS", "NYK", "PHI", "BRK", "TOR", "MIL", "CLE", "IND", "CHI", "DET", "ORL", "MIA", "ATL", "CHO", 
    "WAS", "DEN","MIN", "OKC", "UTA", "POR", "LAC", "PHO", "SAC", "LAL", "GSW", "NOP", "DAL","HOU", "MEM", "SAS"
    ]


result = requests.get("https://www.basketball-reference.com/teams/BOS/2024_games.html")

# base_url = ("https://www.basketball-reference.com/teams/{}/2024_games.html")

soup = bs4.BeautifulSoup(result.text, 'lxml')
print(soup)

table = soup.select("table#games.sortable.stats_table")
# print(table)

pd_table = pd.read_html(StringIO(str(table)))[0]
print(pd_table)

# Loops through the teams list and formats a URL specific for each team, then performs a request to make sure this is a valid URL address.
# for team in teams:
#     base_url = base_url.format(team)
#     res = requests.get(base_url)

#     print(f"Team: {team}, Status Code: {result.status_code}")

def get_data(team_list):
    pass

# Print entire table
# print(pd_table)
#
# Print individual column
# print(pd_table["Date"])
#
# Print individual row
# print(pd_table.loc[0])
#
# Need to fix this, it doesn't create a properly formatted json file.
# jsn = pd_table.to_json("temp.json", orient="records", lines=True)
# print(jsn)

def get_date():
    for date in pd_table["Date"]:
        if date == "Date":
            pass
        else:
            # print(date)
            return date

def get_opp():
    for opp in pd_table["Opponent"]:
        if opp == "Opponent":
            pass
        else:
            # print(opp)
            return opp
            

def get_pnt():
    for pnt in pd_table["Tm"]:
        if pnt == "Tm":
            pass
        else:
            # print(pnt)
            return pnt
            


def get_opp_pnt():
    for opp_pnt in pd_table["Opp"]:
        if opp_pnt == "Opp":
            pass
        else:
            # print(opp_pnt)
            return opp_pnt
            

def calc_win(pnt, opp_pnt, opp):
    result = int(pnt) - int(opp_pnt)
    if pnt > opp_pnt:
        print(f"""Boston: {pnt}\n{opp}: {opp_pnt}\n""")
        print(f"Boston beat {opp} by {result}")
    else:
        print(f"{opp} won by {result}")
    # print(result)

    
opp = get_opp()
pnt = get_pnt()
opp_pnt = get_opp_pnt()


calc_win(pnt, opp_pnt, opp)    
