from abc import ABC, abstractmethod

class Verificar(ABC):

    @abstractmethod
    def verificar (self) -> bool:
        pass