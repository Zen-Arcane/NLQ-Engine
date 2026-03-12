import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Table

def generate_excel(data):

    df = pd.DataFrame(data)

    file_path = "report.xlsx"
    df.to_excel(file_path, index=False)

    return file_path


def generate_pdf(data):

    file = "report.pdf"

    columns = data[0].keys()
    rows = [list(columns)] + [list(d.values()) for d in data]

    pdf = SimpleDocTemplate(file)
    table = Table(rows)

    pdf.build([table])

    return file