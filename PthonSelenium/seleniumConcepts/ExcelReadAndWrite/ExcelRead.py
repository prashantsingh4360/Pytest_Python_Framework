import openpyxl

book=openpyxl.load_workbook("G:\\Learning_23_Workspace\\Pycharm WorkSpace_May25\\PthonProject\\PthonSelenium\\seleniumConcepts\\ExcelReadAndWrite\\ExcelFileDemo.xlsx")
sheet=book.active   #read the active sheet
cell1=sheet.cell(row=1,column=1)    #read the cell and row
# print(cell1.value)

# sheet.cell(row=4,column=2).value="Demo"     #write operation
# print(sheet.cell(row=3,column=2).value)
#
#
# print((sheet.max_row))
# print((sheet.max_column))
#
# var=sheet['B3'].value
# print(var)


for i in range(1,sheet.max_row+1):
    for j in range(1,sheet.max_column+1):
        print(sheet.cell(row=i, column=j).value)
