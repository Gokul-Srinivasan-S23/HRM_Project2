from openpyxl import load_workbook


# Read login credentials and expected results from Excel
def get_login_data(file_path, sheet_name="Sheet1"):
    workbook = load_workbook(file_path)
    sheet = workbook[sheet_name]

    data = []
    # Start from row 2 to skip header row
    for row in sheet.iter_rows(min_row=2, values_only=True):
        if row[0] is None and row[1] is None:
            continue
        username = row[0]
        password = row[1]
        expected = row[2]
        data.append((username, password, expected))

    workbook.close()
    return data
