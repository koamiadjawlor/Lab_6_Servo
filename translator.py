# Soumettez ce fichier via brightspace

# Vous ne devriez pas modifier la signature (nom, entrée, type de retour) de cette fonction.
def traduit(angle: float) -> int: #fonction qui convertit un angle en degrés vers l'entrée correspondante pour la méthode duty_u16 de la classe servo
	"""
	Convertit un angle en degrés vers l'entrée correspondante
	pour la méthode duty_u16 de la classe servo

	Voir https://docs.micropython.org/en/latest/library/machine.PWM.html pour plus
	de détails sur la méthode duty_u16
	"""
	# Votre code ici
	if angle < 0: #limiter l'angle entre 0 et 180 degrés
			angle = 0
	elif angle > 180: #limiter l'angle entre 0 et 180 degrés
        	angle = 180

	largeur_de_impulsion = 500 + (2500 - 500) * angle / 180 #type:ignore #calcul de la largeur de l'impulsion en microsecondes
	cycle_de_fonctionnement = largeur_de_impulsion / 20000 #calcul du cycle de fonctionnement

	return int(round(cycle_de_fonctionnement * 65535)) #conversion du cycle de fonctionnement en une valeur entre 0 et 65535