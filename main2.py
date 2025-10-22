from selenium import webdriver
from selenium.webdriver.common.by import By
from openpyxl import load_workbook
from width_of_cells import get_display_width
from selenium.webdriver.common.keys import Keys
import time


wb = load_workbook("selenium_practice2.xlsx")
ws = wb.active

univ_name = input("type the name of an univ > ")

driver = webdriver.Chrome()
driver.get("https://www.google.com")
driver.get("https://www.google.com/maps")
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys(univ_name + " ")

