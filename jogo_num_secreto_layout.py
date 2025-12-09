from random import randint
import customtkinter as ctk

numsecreto = randint(1, 10)
num = 0
tentativas = 1

ctk.set_appearance_mode('light')

def tentativa():
    global tentativas #permite que a variavel seja editada dentro dsa função

    try:
        num = int(camponum.get()) #faz com que o número inserido não seja interpretado como str
    except ValueError:
        resultado.configure(text='Digite um número válido!', text_color='red')
        return

    if num == numsecreto:
        resultado.configure(text=f'Você acertou o número secreto {numsecreto} em {tentativas} tentativas!',text_color='green')
    elif num > numsecreto:
        resultado.configure(text='O número secreto é menor',text_color='red')
    elif num < numsecreto:
        resultado.configure(text='O número secreto é maior',text_color='red')

    tentativas += 1

jogo = ctk.CTk() #cria a janela principal de um aplicativo
jogo.title('Jogo do número secreto') #cria um título para a aplicação
jogo.geometry('500x500') #define o tamanho da janela da aplicação

mensagem = ctk.CTkLabel(jogo,text='Tente adivinhar o número secreto!')
mensagem.pack(pady=10)

camponum = ctk.CTkEntry(jogo,placeholder_text='Chute um número (1 a 10)')
camponum.pack(pady=10)

botaoadivinhar = ctk.CTkButton(jogo,text='ADIVINHAR!',command=tentativa)
botaoadivinhar.pack(pady=10)

resultado = ctk.CTkLabel(jogo,text='')
resultado.pack(pady=10)

# print('Você acertou o número secreto ({}) em {} tentativas!'.format(numsecreto, tentativas))

jogo.mainloop() #inicia a aplicação