import openpyxl

book=openpyxl.load_workbook("G:\\Learning_23_Workspace\\Pycharm WorkSpace_May25\\PthonProject\\PthonSelenium\\seleniumConcepts\\ExcelReadAndWrite\\ExcelFileDemo.xlsx")
sheet=book.active   #read the active sheet
dic = {}

for i in range(1,sheet.max_row+1):
     if sheet.cell(row=i,column=1).value=="Test2":
        for j in range(1,sheet.max_column+1):       # starting range of the column can be change
            print(sheet.cell(row=i, column=j).value)
