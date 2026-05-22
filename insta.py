from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException
from webdriver_manager.chrome import ChromeDriverManager
import random
import time

# 1. Configurar o Google Chrome para abrir em janela anônima
chrome_options = Options()
chrome_options.add_argument("--incognito")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option("useAutomationExtension", False)
#chrome_options.add_argument("--headless") # Descomente se quiser que rode invisível, mas o Instagram bloqueia mais fácil

# Iniciar o navegador
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
wait = WebDriverWait(driver, 20) # Tempo máximo de espera para os elementos carregarem


def close_possible_popups():
    xpaths = [
        "//button[contains(., 'Agora não') or contains(., 'Agora nao') or contains(., 'Not Now')]",
        "//button[contains(., 'Fechar') or contains(., 'Close')]",
        "//div[@role='dialog']//button"
    ]
    for xpath in xpaths:
        try:
            btn = driver.find_element(By.XPATH, xpath)
            if btn.is_displayed() and btn.is_enabled():
                btn.click()
                time.sleep(1)
                return
        except Exception:
            continue


def js_click(element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    time.sleep(0.5)
    driver.execute_script("arguments[0].click();", element)


def send_and_verify(comment_xpath, timeout=10, use_post_click=True):
    """Clica em Postar (se disponível) e verifica se o campo de comentário ficou vazio."""
    if use_post_click:
        try:
            post_button = wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//button[normalize-space(.)='Postar' or contains(normalize-space(.), 'Postar') or normalize-space(.)='Post']")
            ))
            js_click(post_button)
        except Exception:
            # fallback para enviar com Enter
            try:
                area = driver.find_element(comment_xpath[0], comment_xpath[1])
                area.send_keys(Keys.ENTER)
            except Exception:
                print("⚠️ Não foi possível acionar Postar por clique nem Enter")

    # Verifica se o campo de comentário foi limpo
    end = time.time() + timeout
    while time.time() < end:
        try:
            area = driver.find_element(comment_xpath[0], comment_xpath[1])
            val = (area.get_attribute('value') or '').strip()
            if val == "":
                print("✅ Chat está vazio após o envio")
                return True
        except Exception:
            # elemento pode sumir temporariamente; continuar tentando
            pass
        time.sleep(0.5)
    print("⚠️ O chat não ficou vazio após envio dentro do tempo limite")
    return False

try:
    # 2. Acessar a página de login do Instagram
    print("Acessando o Instagram...")
    driver.get("https://www.instagram.com/accounts/login/")

    # 3. Fazer Login
    print("Aguardando o formulário de login...")
    username_input = wait.until(EC.visibility_of_element_located((By.NAME, "email")))
    password_input = wait.until(EC.visibility_of_element_located((By.NAME, "pass")))

    print("Preenchendo credenciais...")
    username_input.clear()
    username_input.send_keys("**************")
    password_input.clear()
    password_input.send_keys("**************")

    # Envia o formulário de login com a tecla Enter
    print("Enviando o formulário de login...")
    password_input.send_keys(Keys.RETURN)

    # Aguarda a resposta do login e possíveis telas de continuação
    print("Aguardando o login concluir...")
    time.sleep(10)

    if "onetap" in driver.current_url:
        print("Tela de continuar como detectada. Confirmando login...")
        try:
            continue_button = wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(normalize-space(.), 'Continuar') or contains(normalize-space(.), 'Continue as') or contains(normalize-space(.), 'Continuar como')]")
            ))
            js_click(continue_button)
            time.sleep(5)
        except Exception:
            print("Não encontrou botão de continuar, seguindo mesmo assim...")

    # 4. Acessar a link específico do vídeo/post apenas uma vez
    print("Acessando a publicação...")
    post_url = "https://www.instagram.com/**************"
    driver.get(post_url)
    wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

    # 5. Enviar uma mensagem a cada 10 minutos + 0<x<2 minutos aleatórios
    print("Sistema ativo: enviando mensagens periodicamente.")
    comment_xpath = (By.XPATH, "//textarea[contains(translate(@placeholder, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comentário') or contains(translate(@placeholder, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comment') or contains(translate(@aria-label, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comentário') or contains(translate(@aria-label, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'comment')]")

    from selenium.webdriver.common.action_chains import ActionChains

    attempt = 0
    while True:
        attempt += 1
        print(f"Envio periódico {attempt}")

        close_possible_popups()

        try:
            comment_area = wait.until(EC.element_to_be_clickable(comment_xpath))
            js_click(comment_area)
            time.sleep(1)
        except Exception:
            print("⚠️ Não conseguiu abrir campo de comentário. Tentando recarregar a página...")
            driver.refresh()
            wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
            time.sleep(5)
            continue

        actions = ActionChains(driver)
        retries_focus = 3
        while retries_focus > 0:
            try:
                comment_area = wait.until(EC.visibility_of_element_located(comment_xpath))
                driver.execute_script("arguments[0].focus();", comment_area)
                break
            except StaleElementReferenceException:
                retries_focus -= 1
                time.sleep(0.5)

        for char in "@gzmendes":
            try:
                actions.send_keys(char).perform()
            except Exception:
                try:
                    comment_area = wait.until(EC.visibility_of_element_located(comment_xpath))
                    driver.execute_script("arguments[0].focus();", comment_area)
                    actions.send_keys(char).perform()
                except Exception:
                    print(f"⚠️ Falha ao digitar '{char}' no envio periódico {attempt}")
            time.sleep(1)

        print("Aguardando 2 segundos antes de enviar com Enter...")
        time.sleep(2)
        try:
            comment_area = wait.until(EC.visibility_of_element_located(comment_xpath))
            for enter_attempt in range(3):
                comment_area.send_keys(Keys.ENTER)
                time.sleep(0.5)
        except Exception:
            print("⚠️ Não foi possível enviar com Enter 3 vezes")

        sent = send_and_verify(comment_xpath, use_post_click=False)
        if sent:
            print(f"✅ Envio periódico {attempt} verificado.")
        else:
            print(f"⚠️ Envio periódico {attempt} não verificado.")

        random_offset_minutes = random.uniform(0.01, 2.0)
        delay_seconds = 10 * 60 + random_offset_minutes * 60
        print(f"Aguardando {int(delay_seconds // 60)} min e {int(delay_seconds % 60)} seg antes do próximo envio.")
        time.sleep(delay_seconds)

except Exception as e:
    print(f"❌ Ocorreu um erro: {e}")

finally:
    # Fecha o navegador no final
    driver.quit()