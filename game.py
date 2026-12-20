# Personagem: classe mae
# Herói:controlado pelo usuário
# Inimigo: adversário do usuário

class Personagem: 
    def __init__(self, nome, vida, nivel) : 
      self.__nome = nome
      self.__vida = vida
      self.__nivel = nivel

    def get_nome(self):
        return self.__nome
    
    def get_vida(self):
        return self.__vida
    
    def get_nivel(self):
        return self.__nivel
    
    
class Heroi (Personagem):
    def __init__(self, nome, vida, nivel, habilidade):
        super().__init__(nome, vida, nivel)
        self.__habilidade = habilidade
        
    def get_habilidade(self):
        return self.__habilidade
    
    def exibir_detalhes(self):
        return f"{super().exibir_detalhes()}\nHabilidade: {self.get_habilidade()}\n"
    
    
    

class Inimigo(Personagem):
    def __init__(self, nome, vida, nivel, tipo):
        super().__init__(nome, vida, nivel)
        self.__tipo = tipo
    
    def get_tipo (self):
        return self.__tipo
    
    def exibir_detalhes(self):
        return f"{super().exibir_detalhes()}\nTipo: {self.get_tipo()}\n"
    
class Jogo:
    #classe orquestradora do jogo
    def __init__(self) -> None:
        self.heroi = Heroi (nome="Heroi", vida=100, nivel=5, habilidade="Super Força")
        self.inimigo = Inimigo (nome="Morcego", vida=50, nivel=3, tipo="Voador" )

    def iniciar_batalha(self):
        #gerenciar batalhas em turnos
        print ("Iniciando batalha!")
        while self.heroi.get_vida() >0 and self.inimigo.get_vida() >0:
            print ("\nDetalhes dos personagens")
            print (self.heroi.exibir_detalhes())
            print (self.inimigo.exibir_detalhes())

        input("Pressione Enter para atacar...")
        escolha = input ("Escolha 1- Ataque normal, 2- Atque especial: ")
        
        
#Criar instância do jogo e iniciar partida
jogo=Jogo()
jogo.iniciar_batalha()
        
        