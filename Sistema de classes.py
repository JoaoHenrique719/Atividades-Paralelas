# O sistema de classes em python serve para definir um conjunto de atributos e métodos (hábitos ou ações) para certos
#tipos de classes, o professor passou dois exemplos e eu vou explicar o funcionamento de classes no segundo.

# Primeiro exemplo:
#  class Pessoa:
#     def __init__(self, nome, endereco, idade):

#         self.nome = nome
#         self.endereco = endereco
#         self.idade = idade

#     def descrever(self):
#         return f"{self.nome} {self.endereco} {self.idade}"

#     def alterar(self, novo_endereco):
#         self.endereco = input("Digite o novo endereço: ")

# minha_pessoa = Pessoa("João Henrique", "Brasil", 19)
# print (minha_pessoa.descrever())

# minha_pessoa.alterar("Argentina")
# print (minha_pessoa.descrever())


#Segundo exemplo:

# Primeiro é preciso definir qual será a classe e quais os seus atributos, os atributos ficam entre parênteses no "def"
# e precisam passar pelo self abaixo. A classe sempre começa em Maiúsculo, não é obrigatório, mas faz parte do conjunto
# de boas práticas (se outra pessoa ver em minúsculo é capaz de puxar a sua orelha).
# O self chama a instância específica e manipula ela, self.nome significa que estamos pegando a instância "nome" e
# manipulamos ela para ser chamada apenas por "nome".
class Aluno:
    def __init__(self, nome, matricula, curso):
        self.nome = nome
        self.matricula = matricula
        self.curso = curso


# Aqui a gente começa a definir os métodos, que vão manipular os atributos que já foram colocadas, o primeiro só
# retorna na tela o que já foi definido (ele não retorna agora, só vai retornar quando pedir pela aplicação do método.)

    def consultar(self):
        return f"{self.nome} {self.matricula} {self.curso}"

# O segundo método serve para alterar um outro atributo, mostrando o novo atributo  que vai ser digitado no input.
    def alterar_curso(self):
        self.curso = input ("Digite o novo curso: ")

# Como os atributos já estão feitos, aqui nos vamos colocar os valores de um AlunoA e depois exibir na tela.
alunoA = Aluno("João", 987, "pesquisa avançada")
print (alunoA.consultar())
# E agora vamos usar os dois métodos, o primeiro vai alterar uma informação que já foi dada e o segundo vai exibir
# o novo conjunto de dados.
alunoA.alterar_curso()
print(alunoA.consultar())

#Coisas que ele também explicou na Aula:

# Herança: É quando uma classe "filho" herda o conjunto de atributos e métodos da classe pai, sendo usado pra evitar
# repetição no código, o professor só explicou e não deu exemplos.

# Polimorfismo: Em resumo, permite que duas classes diferentes usem o mesmo método, como uma classe "cartão de crédito"
# e "Pix" usem o método pagar, é o mesmo método sendo usada por classes diferentes.

# O conjunto de boas práticas que citei na linha 28 surgiu na PEP 8 em 2001, onde foi feita uma convenção por
#  Guido van Rossum e Barry Warsaw e decidiram um conjunto de boas práticas que devem ser seguidas.
