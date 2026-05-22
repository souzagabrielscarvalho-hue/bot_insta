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
    post_url = 'https://www.instagram.com/p/DS9HP3PDUz1/?img_index=1'
    driver.get(post_url)
    wait.until(lambda d: d.execute_script('return document.readyState') == 'complete')
    comment_xpath = "//textarea[contains(translate(@placeholder, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comentário') or contains(translate(@placeholder, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comment') or contains(translate(@aria-label, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comentário') or contains(translate(@aria-label, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comment')]"
    comment_area = wait.until(EC.element_to_be_clickable((By.XPATH, comment_xpath)))
    comment_area.click()
    time.sleep(1)
    # Type mention
    for char in '@zamboni.tg':
        comment_area.send_keys(char)
        time.sleep(0.3)
    time.sleep(1)
    # find container near textarea
    textarea = driver.find_element(By.XPATH, comment_xpath)
    container = textarea.find_element(By.XPATH, './ancestor::form | ./ancestor::div[contains(@class, "_") or contains(@role, "textbox") or contains(@class, "x")]')
    print('container tag:', container.tag_name)
    # list buttons inside container and following siblings
    elems = container.find_elements(By.XPATH, './/button | .//input[@type="submit"] | following-sibling::button')
    print('found', len(elems), 'candidate buttons in/near container')
    for i, b in enumerate(elems, 1):
        try:
            txt = b.text.strip()
            aria = b.get_attribute('aria-label')
            role = b.get_attribute('role')
            disabled = b.get_attribute('disabled')
            cls = b.get_attribute('class')
            outer = b.get_attribute('outerHTML')
            print('---')
            print(i, 'text=', repr(txt), 'aria=', repr(aria), 'role=', repr(role), 'disabled=', repr(disabled), 'class=', repr(cls))
            print('outer:', outer[:800])
        except Exception as e:
            print('err reading button', i, e)
    # also search globally for common labels
    candidates = driver.find_elements(By.XPATH, "//button[normalize-space(.)='Postar' or normalize-space(.)='Publicar' or normalize-space(.)='Post' or normalize-space(.)='Public']")
    print('global exact candidates:', len(candidates))
    for i, b in enumerate(candidates,1):
        print(i, b.get_attribute('outerHTML')[:600])
    time.sleep(5)
except Exception:
    traceback.print_exc()
finally:
    driver.quit()
