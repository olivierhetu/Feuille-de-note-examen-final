from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def envoyer(self, destinataire: str, message: str) -> None:
        pass
    
class NotificationCourriel(Notification):
    def envoyer(self, destinataire: str, message: str) -> None:
        print(f"Envoi d'un courriel à {destinataire} : {message}")
        
class NotificationSMS(Notification):
    def envoyer(self, destinataire: str, message: str) -> None:
        print(f"Envoi d'un SMS à {destinataire} : {message}")
        
class NotificationConsole(Notification):
    def envoyer(self, destinataire: str, message: str) -> None:
        print(f"Affichage sur la console {destinataire} : {message}")

class CreerNotification:
    _instances : dict[tuple[str], Notification] = {
        "courriel": NotificationCourriel(),
        "sms": NotificationSMS(),
        "console": NotificationConsole()
    }
    
    @classmethod
    def creer_notification(cls, canal: str) -> Notification:
        if canal not in cls._instances:
            raise ValueError(f"Canal de notification inconnu : {canal}")
        return cls._instances[canal]