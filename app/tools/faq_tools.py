# Load F and Q file

import json


path="app\tools\faq_tools.py"

def fq_json(path):
    with open(path,"r",encoding="utf-8") as file:
        data=data.load(file)
    return data
