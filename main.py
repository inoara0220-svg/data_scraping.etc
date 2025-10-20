from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from openpyxl import Workbook
from width_of_cells import get_display_width

wb = Workbook()
ws = wb.active
ws.cell(row=1, column=1).value = "Title"
ws.cell(row=1, column=2).value = "Author"

service = Service(executable_path="chromedriver")

driver = webdriver.Chrome(service=service)

driver.get("https://zenkokushotenin-manga.jp/")

driver.implicitly_wait(5)

title = driver.title

titles = driver.find_elements(by=By.CLASS_NAME, value="title")
authors = driver.find_elements(by=By.CLASS_NAME, value="auther")
titles_texts = [t.text for t in titles]
authors_texts = [a.text for a in authors]
num_titles = len(titles)


driver.quit()

for i in range(num_titles):
    ws.cell(row=i+2, column=1).value = titles_texts[i]
    ws.cell(row=i+2, column=2).value = authors_texts[i] if i < len(titles_texts) else ""


ws.column_dimensions['A'].width = max(get_display_width(title) for title in titles_texts) + 2
ws.column_dimensions['B'].width = max(get_display_width(author) for author in authors_texts) + 2

wb.save("selenium_practice1.xlsx")

