from abc import ABC, abstractmethod 

class SomAnimal(ABC):
    @abstractmethod
    def emitir_som(self):
        pass

class Animal():
    def __init__(self,nome,idade):
        self.__nome=nome
        self.__idade=idade

    def apresentar(self):
        print("Óla, meu nome é %s e tenho %d anos"%(self.__nome,self.__idade))
        
@abstractmethod
def emitir_som(self):
   pass

class Cachorro(Animal,SomAnimal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.__raca = raca 

    def emitir_som(self):
        print("au,au")
       
class Gato(Animal,SomAnimal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.__raca = raca 

    def emitir_som(self):
        print("miau")

class Vaca(Animal,SomAnimal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.__raca = raca 

    def emitir_som(self):
        print("Muuuu")

c1=Cachorro("tigrao",4,"Fila Brasileiro")
g1=Gato("mimi",2,"Bemgal")
v1=Vaca("Sete copa",4,"Girolando")


c1.apresentar()
c1.emitir_som()

g1.apresentar()
g1.emitir_som()

v1.apresentar()
v1.emitir_som()

#1 é para indicar que um método é obrigatório e deve ser implementado pelas subclasses.
#2 nao vai criar objetos da classe.
#3 a diferença é que a herança uma classe herda atributos e metodos de outra, e na interface define apenas o que deve ser implementado