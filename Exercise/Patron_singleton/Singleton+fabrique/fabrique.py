# fabrique.py  ← À COMPLÉTER


from convertisseurs import (
    ConvertisseurCSVversJSON,
    ConvertisseurJSONversCSV
)

def get_convertisseur(format_entree: str, format_sortie: str):

    if format_entree == "csv" and format_sortie == "json":
        return ConvertisseurCSVversJSON()

    elif format_entree == "json" and format_sortie == "csv":
        return ConvertisseurJSONversCSV()

    else:
        raise ValueError(
            f"Conversion non supportée : {format_entree} → {format_sortie}."
        )
