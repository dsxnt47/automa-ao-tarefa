import pyautogui
import time


pyautogui.PAUSE = 1.0  # faz uma pausa de 1 segundo entre cada comando do bot
pyautogui.FAILSAFE = True # de o bot pirar, jogue o mouse no canto superior esquerdo

def executar_bot():
    print("O bot vai começar em 5 segundos. Prepare a tela!")
    time.sleep(1)

    # exemplo de fluxo: abrir o Menu Iniciar e procurar o Bloco de Notas
    pyautogui.press('win') 
    pyautogui.write('bloco de notas')
    pyautogui.press('enter')
    
    # espera o bloco de notas abrir
    time.sleep(2)
    
    # vai escrever a seguinte mensagem
    pyautogui.write('Ola! Este e um teste de automacao de RPA com Python.', interval=0.1)
    
    print("Tarefa concluída com sucesso!")

if __name__ == "__main__":
    executar_bot()
    
# aproveite meu mano