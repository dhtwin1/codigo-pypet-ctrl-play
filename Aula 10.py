import json
import time
import cv2

class Pet:
    def __init__(self, nome, especie):
            self.nome = nome
            self.especie = especie
            self.fome = 50
            self.felicidade = 50
            self.energia = 50
            self.nascimento = time.time()
            self.vida_maxima = 10
            self.ultimo_update = time.time()
            self.morto = False
    def alimentar(self):
        self.fome -= 10
        self.felicidade += 5
        self.fome = max(self.fome, 0)
        self.felicidade = min(self.felicidade, 100)
        print(f"{self.nome} comeu!")
    def dormir(self):
        self.energia += 30
        self.fome += 5
        self.energia = min(self.energia, 100) #min ou max? Por que?
        self.fome = min(self.fome, 100) #min ou max? Por que?
        print(f"{self.nome} dormiu!")
    def brincar(self):
        if self.energia <= 0:
            print(f"{self.nome} está cansado!")
            return
        self.felicidade += 10 #Ao brincar, alguma coisa vai subir
        self.energia -= 10 #Ao brincar, alguma coisa vai diminuir
        self.fome += 10 #Ao brincar, uma outra coisa vai subir, mas essa propriedade subir pode não ser bom.
        self.felicidade = min(self.felicidade, 100) #min ou max? Por que?
        self.energia = max(self.energia, 0) #min ou max? Por que?
        self.fome = min(self.fome, 100) #min ou max? Por que?
        print(f"{self.nome} brincou!")
    def verificar_estado(self):
        if(self.fome>=100):
            return False
        if(self.felicidade<=0):
            return False
        if(self.energia<=0):
            return False
        return True
    def mostrar_status(self):
        print("A fome de", self.nome, "é de: ", self.fome) 
        print("A felicidade de", self.nome, "é de: ", self.felicidade)
        print("A energia de", self.nome, "é de: ", self.energia)
    def calcular_idade(self):
        segundos_vividos = time.time() - self.nascimento  #Pense: Como calcular o tempo de vida do pet?
        minutos = int(segundos_vividos // 60)  # Conversão para minutos
        return minutos    #Qual variável essa função deve retornar? 
    
    def passar_tempo(self):
        agora = time.time()    #Como pegar o tempo atual mesmo?


        minutos = int((agora - self.ultimo_update) // 60)


        if minutos > 0:
            self.fome = max(self.fome + minutos * 5, 100)   #min ou max? 
            self.felicidade = min(self.felicidade - minutos * 3, 0) #min ou max?
            self.energia = min(self.energia - minutos * 2, 0)   # min ou max? 


            self.ultimo_update = ________ # Quando foi o último update? Alguma variável informa isso?


animal = Pet("Chloe", "Cachorro")

while True:


    print("=" * 30)
    print("PET VIRTUAL - PyPet!")
    print("=" * 30)


    print("1 - Alimentar")
    print("2 - Brincar")
    print("3 - Dormir")
    print("4 - Ver status")
    print("5 - Sair")


    opcao = input("Escolha uma opção: ")


    if opcao == "1":
        animal.alimentar()


    elif opcao == "2":
        animal.brincar()


    elif opcao == "3":
        animal.dormir()


    elif opcao == "4":
        animal.mostrar_status()


    elif opcao == "5":
        print("saindo...")
        break


    if not animal.verificar_estado():
        print("Chloe morreu :/")
        break

