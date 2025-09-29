from selenium import webdriver 
from selenium.webdriver.chrome.service import Service 
from selenium.webdriver.common.by import By 
from selenium.webdriver.common.keys import Keys
import time


def get_movie_review(film):
    service = Service("chromedriver.exe")
    driver = webdriver.Chrome(service=service)

    driver.get(f"https://letterboxd.com/film/{film}/reviews/by/activity/")
        
    click_element = driver.find_element(By.CSS_SELECTOR, "body > div.fc-consent-root > div.fc-dialog-container > div.fc-dialog.fc-choice-dialog > div.fc-footer-buttons-container > div.fc-footer-buttons > button.fc-button.fc-cta-consent.fc-primary-button")
    click_element.click()
    
    more_element = driver.find_element(By.CSS_SELECTOR, "#content > div > div > section > div.viewing-list.-marginblockstart > div:nth-child(1) > article > div > div.js-review > div.body-text.-prose.-reset.js-review-body.js-collapsible-text > p").text  

    driver.quit()
    
    return more_element
        
    

