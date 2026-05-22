from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time, traceback

options = Options()
options.add_argument('--incognito')
options.add_argument('--disable-blink-features=AutomationControlled')
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option('useAutomationExtension', False)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
wait = WebDriverWait(driver, 20)

try:
    driver.get('https://www.instagram.com/accounts/login/')
    username_input = wait.until(EC.visibility_of_element_located((By.NAME, 'email')))
    password_input = wait.until(EC.visibility_of_element_located((By.NAME, 'pass')))
    username_input.clear(); username_input.send_keys('gabrivl_carvalho')
    password_input.clear(); password_input.send_keys('robertodepg501')
    password_input.send_keys(Keys.RETURN)
    time.sleep(10)
    post_url = 'https://www.instagram.com/p/DLtYb1HOm4S/?img_index=1'
    driver.get(post_url)
    wait.until(lambda d: d.execute_script('return document.readyState') == 'complete')
    comment_xpath = "//textarea[contains(translate(@placeholder, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comentário') or contains(translate(@placeholder, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comment') or contains(translate(@aria-label, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comentário') or contains(translate(@aria-label, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comment')]"
    comment_area = wait.until(EC.element_to_be_clickable((By.XPATH, comment_xpath)))
    comment_area.click()
    time.sleep(1)
    comment_area = wait.until(EC.visibility_of_element_located((By.XPATH, comment_xpath)))
    for char in '@ingrid.horst':
        comment_area.send_keys(char)
        time.sleep(0.5)
    time.sleep(2)
    suggestions = driver.find_elements(By.XPATH, "//div[@role='presentation']//div[contains(., 'ingrid') or contains(., 'Ingrid') or contains(., 'horst') or contains(., 'Ingrid Horst')] | //div[contains(@role,'option') or @role='button' or @role='menuitem']")
    print('suggestions count', len(suggestions))
    for idx, s in enumerate(suggestions, 1):
        try:
            text = s.text.strip()
            html = s.get_attribute('outerHTML')
            print('---')
            print(idx, repr(text))
            print(html[:600])
        except Exception as e:
            print('err', idx, e)
    print('url after suggestions', driver.current_url)
    time.sleep(10)
except Exception:
    traceback.print_exc()
finally:
    driver.quit()
