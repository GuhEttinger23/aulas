# def inverter_texto(texto: str) -> str:
#     return texto[::-1]
# def contar_palavras(texto: str) -> str:
#   palavras = texto.split()
#   return len(palavras)
# def is_palindrome(texto: str) -> str:
 
#   texto = texto.lower().replace(" ", "")  # Remove espaços e converte para minúsculas
#   return texto == texto[::-1]  # Compara com a string invertida

# def menu():
#    while True:
#          print(''''
#         Escolha uma das opçoes: 
              
#           1- Inverter
#           2- Contar
#           3- Palindrome
#           4- Sair
#                ''')
#          opcao = input("Digite uma das opcoes: ")
     
#          if opcao == '1':
#             palavra = input("Digite o seu texto ou palavra: ")

#             print(inverter_texto(palavra))

#          elif opcao == '2':
#             palavra = input("Digite o seu texto ou palavra: ")
 
#             print(contar_palavras(palavra))

#          elif opcao == '3':
#             palavra = input("Digite o seu texto ou palavra: ")

#             print(is_palindrome(palavra))

#          elif opcao == '4':
#             break
#          else:
#             print("Digite alguma das opcoes a cima")