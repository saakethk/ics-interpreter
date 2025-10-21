import requests
import os
from dotenv import load_dotenv

load_dotenv()

def get_raw_ICS_content(url: str) -> str:
    res = requests.get(url)
    return res.text

def check_line(line: str) -> int:
    exceptions = ["-"]
    index = -1
    not_found = True
    while (not_found and index < len(line) - 1):
        index += 1
        if (line[index].isalnum() == False) and (line[index] not in exceptions):
            not_found = False
    if line[:index] != line[:index].upper():
        return -1
    return index

def split_ICS_content(raw_text: str) -> list[dict]:
    lines = raw_text.split("\n")
    lines = [line for line in lines if line] # Checks each line is non-empty
    events = []
    line_num = 0
    while line_num < len(lines):
        event = {}
        prev_key = ""
        while lines[line_num][:3] != "END":
            index = check_line(lines[line_num])
            if index > 0:
                key = lines[line_num][:index]
                value = lines[line_num][index+1:]
                event[key] = value
                prev_key = key
                # print(prev_key)
            else:
                print(prev_key)
                event[prev_key] += lines[line_num]
            line_num += 1
        events.append(event)
        line_num += 1
    return events

example_url = os.getenv("ICAL_EXAMPLE_URL")
if example_url != None:
    raw_text = get_raw_ICS_content(url=example_url)
    split_ICS_content(raw_text=raw_text)
# print(check_line("HTTPS://"))