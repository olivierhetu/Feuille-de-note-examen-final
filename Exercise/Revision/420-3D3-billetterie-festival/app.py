from flask import Flask, render_template, request
from src import spectacle, journee, festival
app = Flask(__name__)

# --- Données de départ ---
# Vous remplacerez ces structures par vos propres classes au fil des stories.
spectacle1 = spectacle.Spectacle("Les Étoiles du Nord", "Grande Scène", "19h00", "pop", 5, 45.0, "disponible")
spectacle2 = spectacle.Spectacle("DJ Soleil", "Grande Scène", "22h00", "électro", 5, 40.0, "disponible")
spectacle3 = spectacle.Spectacle("Trio Harmonie", "Scène Jazz", "18h00", "jazz", 3, 35.0, "disponible")
journee1 = journee.Journee("Vendredi") 

spectacle4 = spectacle.Spectacle("Voix du Fleuve", "Grande Scène", "20h00", "folk", 5, 50.0, "disponible")
spectacle5 = spectacle.Spectacle("Quatuor Montréal", "Scène Classique", "17h00", "classique", 4, 55.0, "disponible")
spectacle6 = spectacle.Spectacle("Rythmes du Monde", "Scène Jazz", "21h00", "world", 3, 38.0, "disponible")
journee2 = journee.Journee("Samedi")

spectacle7 = spectacle.Spectacle("Grand Finale", "Grande Scène", "21h00", "pop", 5, 60.0, "disponible")
spectacle8 = spectacle.Spectacle("Jazz Fusion Session", "Scène Jazz", "16h00", "jazz", 3, 35.0, "disponible")
spectacle9 = spectacle.Spectacle("Acoustic Corner", "Scène Émergence", "14h00", "folk", 2, 25.0, "disponible")
journee3 = journee.Journee("Dimanche")

festival = festival.Festival("Festival Montréal en Fête")
festival.ajouter_journee(journee1)
journee1.ajouter_spectacle(spectacle1)
journee1.ajouter_spectacle(spectacle2)
journee1.ajouter_spectacle(spectacle3)
festival.ajouter_journee(journee2)
journee2.ajouter_spectacle(spectacle4)
journee2.ajouter_spectacle(spectacle5)
journee2.ajouter_spectacle(spectacle6)
festival.ajouter_journee(journee3)
journee3.ajouter_spectacle(spectacle7)
journee3.ajouter_spectacle(spectacle8)  
journee3.ajouter_spectacle(spectacle9)



@app.route("/")
def accueil():
    tri = request.args.get("tri", "jour")
    # Construction du programme par jour (par défaut, avant la story 2)
    programme = {j.nom: j.spectacles for j in festival.journees}
    return render_template("accueil.html", festival=festival, programme=programme, tri=tri)


if __name__ == "__main__":
    app.run(debug=True)