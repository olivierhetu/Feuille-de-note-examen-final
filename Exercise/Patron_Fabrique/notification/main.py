# main.py
from notifications import CreerNotification

canaux = ["console", "courriel", "sms"]

destinateur = {"console": "Alice", "courriel": "alice@example.com", "sms": "555-1234"}

for canal in canaux:
    notif = CreerNotification.creer_notification(canal)
    notif.envoyer(destinateur[canal], "Votre conversion est terminée.")

print()

try:
    CreerNotification.creer_notification("fax")
except ValueError as e:
    print(f"Erreur : {e}")