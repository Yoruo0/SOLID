from .exame_interface import Verificar

class ExameRaioX(Verificar):

    def __init__(self, paciente:str , parte_corpo:str, laudo_previo:bool):
        self.paciente = paciente
        self.parte_corpo = parte_corpo
        self.laudo_previo = laudo_previo
        
    def verificar(self):
        if self.laudo_previo or self.parte_corpo == "torax":
            return True
        else:
            return False