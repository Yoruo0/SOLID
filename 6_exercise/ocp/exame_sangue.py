from .exame_interface import Verificar

class ExameSangue(Verificar):

    def __init__(self, paciente:str , jejum_horas:int):
        self.paciente = paciente
        self.jejum_horas = jejum_horas
        
    def verificar(self):
        if self.jejum_horas >= 12:
            return True
        else:
            return False