import camelot

tables = camelot.read_pdf('file:///C:/Users/User/Downloads/camp.pdf', pages='1')
print(tables)

tables.export('camp.csv', f='csv', compress=True)
tables[0].to_csv('camp.csv')