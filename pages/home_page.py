from PyPDF2 import PageObject
from dataclasses import dataclass

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from enum import Enum

@dataclass
class HomePage:
    language: str


    def open_browser(self):
        options=Options()
        self.driver = webdriver.Chrome(options=options)
        self.driver.get("https://ru.ipakyulibank.uz/physical")

    def click_change_language_button(self):
        WebDriverWait(self.driver,10).until(EC.presence_of_element_located((By.CSS_SELECTOR, 'div.i-select-container'))).click()

    def choose_language(self):
        if self.language=="Uzbek":
            WebDriverWait(self.driver,10).until(EC.presence_of_element_located((By.XPATH, """//*[text()="O'zb"]"""))).click()

    def language_button_name(self):
        if self.language=="Uzbek":
            element=self.driver.find_element(By.XPATH, """//*[contains(@class,"i-select-container__label") and contains(.,"O'zb")]""")
            return element.text

class language_name(Enum):
    Uzbek = "O'zb"






