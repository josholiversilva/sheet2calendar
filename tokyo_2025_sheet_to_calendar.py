import gspread
import json
import csv
from oauth2client.service_account import ServiceAccountCredentials
from gspread.spreadsheet import Spreadsheet

def convert_to_calendar(spreadsheet: Spreadsheet):
    # Get Spreadsheet values
    value_response = spreadsheet.values_get("C1:Q3")
    if value_response.get('values'):
        values = value_response.get('values')

        cols = len(values)
        rows = len(values[0]) if len(values) > 0 else 0

        with open('calendar.csv', 'w', newline='', encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            calendar_headers = ['Start Date', 'Subject', 'Description', 'All Day Event', 'Private']
            writer.writerow(calendar_headers)

            for r in range(rows):
                calendar_row = ['', '', '', True, False]

                for c in range(cols):
                    print(values[c][r])

                    # C1 = Start Date
                    # C2 = Subject
                    # C3 = Description
                    calendar_row[c] = values[c][r] if c != 0 else values[c][r].split(' ')[0]

                writer.writerow(calendar_row)
    

def write_to_cell(spreadsheet: Spreadsheet, content, range):
    spreadsheet.values_update(range, params={
                    'valueInputOption': 'USER_ENTERED'
                },
                body={
                    'values': content
                })


if __name__ == "__main__":
    scope = ["https://www.googleapis.com/auth/spreadsheets", "https://www.googleapis.com/auth/drive"]

    cred_file = "sheets_key.json"

    with open(cred_file, 'r') as f:
        creds = ServiceAccountCredentials.from_json_keyfile_dict(json.load(f))

    gc = gspread.authorize(creds)
    spreadsheet = gc.open_by_url("https://docs.google.com/spreadsheets/d/1OFJSMrwDQq80G2kxOyxJXHK2HLS8lQXVhkv5Y4zRv2c")


    convert_to_calendar(spreadsheet)
    # write_to_cell(spreadsheet, [["Hi Babe, I love you"]], "S1:S2")
                