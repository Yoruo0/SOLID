from abc import ABC, abstractmethod

class Verificar(ABC):
    @abstractmethod
    def verificar(self) -> bool:
        pass

class ExameSangue(Verificar):
    def __init__(self, paciente, jejum_horas):
        self.paciente = paciente
        self.jejum_horas = jejum_horas

    def verificar(self) -> bool:
        return self.jejum_horas >= 8

class ExameRaioX(Verificar):
    def __init__(self, paciente, parte_corpo):
        self.paciente = paciente
        self.parte_corpo = parte_corpo

    def verificar(self) -> bool:
        return self.parte_corpo != ""

class AprovaExame:
    def aprovar_solicitacao_exame(self, exame: Verificar):
        """
        Note que os IFs e ELIFs sumiram! 
        Não importa qual exame chegue, o código é o mesmo.
        """
        if exame.verificar():
            print(f"Exame aprovado com sucesso!")
        else:
            print(f"Exame reprovado. Condições não atendidas.")

exame_sangue = ExameSangue("Rex", 10)
exame_raio_x = ExameRaioX("Thor", "Pata Esquerda")


aprovador = AprovaExame()

aprovador.aprovar_solicitacao_exame(exame_sangue)
aprovador.aprovar_solicitacao_exame(exame_raio_x)