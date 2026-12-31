"""Tableau de bord animé SEIR. Lancer avec python visualisation_v2.py."""
import argparse
import math

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle
from matplotlib.widgets import Button, Slider

from modele_sir import ModeleSIR, construire_modele
from parametres import ParametresSIR

# COULEURS = {"S": "#43b5a0", "E": "#e9a23b", "I": "#e45b62", "R": "#638fe0", "D": "grey"}
COULEURS = {"S": "#fdd90b", "E":"#fb9701", "I": "red", "R": "green", "D": "black"}
NOMS = {"S": "Susceptibles", "E": "Exposés", "I": "Infectieux", "R": "Rétablis", "D": "Mort"}
# x, y, largeur, hauteur dans la carte schématique.
ZONES = {
    "foyer": (0.03, 0.06, 0.46, 0.85),
    "ecole": (0.52, 0.61, 0.45, 0.30),
    "travail": (0.52, 0.32, 0.45, 0.25),
    "commerces": (0.52, 0.06, 0.45, 0.22),
}


class ModeleAvecTrace(ModeleSIR):
    """Enregistre les positions réelles à chaque frontière horaire."""

    def __init__(self, individus, parametres, graine=None):
        super().__init__(individus, parametres, graine)
        self.trace = []
        self.temps_trace = 0.0
        self._enregistrer("soir")

    def _enregistrer(self, creneau):
        lieux = tuple(self._lieu(ind, creneau) for ind in self.individus)
        etats = tuple(ind.get_etat() for ind in self.individus)
        self.trace.append((self.temps_trace * 24, lieux, etats))

    def _sous_etape(self, creneau, duree):
        super()._sous_etape(creneau, duree)
        self.temps_trace += duree
        # Un individu rétabli a quitté l'isolement.
        self._isoles = {ind for ind in self._isoles if ind.get_etat() == "I"}
        heure = math.floor(self.temps_trace * 24 + 1e-8) % 24
        self._enregistrer("journee" if 8 <= heure < 20 else "soir")


def calculer_positions(trace, nb_lieux):
    """Place les lieux en grille et les personnes dans chaque lieu."""
    membres = {}
    for _, lieux, _ in trace:
        for i, lieu in enumerate(lieux):
            membres.setdefault(lieu, set()).add(i)
    centres = {}
    positions = {}
    cellules = {}
    for type_lieu, (x, y, largeur, hauteur) in ZONES.items():
        n = max(1, nb_lieux.get(type_lieu, 1))
        cols = min(n, math.ceil(math.sqrt(n * largeur / hauteur)))
        lignes = math.ceil(n / cols)
        cw, ch = largeur / cols, hauteur / lignes
        for identifiant in range(n):
            lieu = (type_lieu, identifiant)
            cx = x + (identifiant % cols + 0.5) * cw
            cy = y + hauteur - (identifiant // cols + 0.5) * ch
            centres[lieu] = (cx, cy)
            cellules[lieu] = (cw, ch)
    for lieu, indices in membres.items():
        cx, cy = centres[lieu]
        cw, ch = cellules[lieu]
        for rang, i in enumerate(sorted(indices)):
            angle = rang * math.pi * (3 - math.sqrt(5))
            rayon = 0.38 * math.sqrt((rang + 0.5) / len(indices))
            positions[(lieu, i)] = (cx + cw * rayon * math.cos(angle),
                                    cy + ch * rayon * math.sin(angle))
    return positions, centres, cellules


def creer_tableau_de_bord(modele):
    trace = modele.trace
    positions, centres, cellules = calculer_positions(trace, modele.parametres.nb_lieux)
    heures = [t for t, _, _ in trace]
    effectifs = {etat: [e.count(etat) for _, _, e in trace] for etat in COULEURS}
    fig = plt.figure(figsize=(14, 8))
    grille = fig.add_gridspec(1, 2, width_ratios=(1.1, 1), left=0.05, right=0.97,
                              top=0.84, bottom=0.24, wspace=0.23)
    carte = fig.add_subplot(grille[0, 0])
    courbes = fig.add_subplot(grille[0, 1])
    fig.suptitle("Simulation SEIR · Tableau de bord", fontsize=17, y=0.97)
    titre = fig.text(0.5, 0.91, "", ha="center", fontsize=12)
    carte.set(xlim=(0, 1), ylim=(0, 1.05), title="Déplacements")
    carte.set_axis_off()
    for type_lieu, (x, y, w, h) in ZONES.items():
        carte.add_patch(Rectangle((x, y), w, h, facecolor="#f1f4f6",
                                  edgecolor="#aebbc5", zorder=0))
        carte.text(x + w / 2, y + h + 0.015, type_lieu.capitalize(),
                   ha="center", fontsize=9)
    for lieu, (cx, cy) in centres.items():
        cw, ch = cellules[lieu]
        carte.add_patch(Rectangle((cx - cw / 2, cy - ch / 2), cw, ch,
                                  fill=False, edgecolor="#d5dde3", linewidth=0.5, zorder=1))
    points = carte.scatter([], [], s=22, zorder=3,alpha=0.8)
    courbes.set(title="Effectifs au cours du temps", xlabel="Temps (jours)",
                ylabel="Nombre d'individus", xlim=(0, max(1, heures[-1] / 24)),
                ylim=(0, max(1, len(modele.individus))))
    courbes.grid(alpha=0.25)
    lignes = {}
    for etat, couleur in COULEURS.items():
        lignes[etat], = courbes.plot([], [], color=couleur, lw=2, label=NOMS[etat])
    curseur = courbes.axvline(0, color="#666666", ls="--", lw=1)
    courbes.legend(loc="best")
    bilan = fig.text(0.5, 0.17, "", ha="center", fontsize=11)
    bouton = Button(fig.add_axes([0.05, 0.055, 0.12, 0.055]), "Pause")
    vitesse = Slider(fig.add_axes([0.29, 0.075, 0.25, 0.025]),
                     "Vitesse (h/s)", 1, 120, valinit=6)
    temps = Slider(fig.add_axes([0.68, 0.075, 0.27, 0.025]),
                   "Heure", 0, max(1, heures[-1]), valinit=0)
    lecture = {"heure": 0.0, "active": True}

    def afficher():
        h = lecture["heure"]
        # La trace normale contient une image par heure.
        a = min(int(h), len(trace) - 1)
        b = min(a + 1, len(trace) - 1)
        fraction = h - a if b != a else 0
        _, lieux_a, etats = trace[a]
        _, lieux_b, _ = trace[b]
        coords = []
        for i, (la, lb) in enumerate(zip(lieux_a, lieux_b)):
            xa, ya = positions[(la, i)]
            xb, yb = positions[(lb, i)]
            coords.append((xa + fraction * (xb - xa), ya + fraction * (yb - ya)))
        if coords:
            points.set_offsets(coords)
            points.set_facecolors([COULEURS[e] for e in etats])
        for etat, ligne in lignes.items():
            ligne.set_data([t / 24 for t in heures[:a + 1]], effectifs[etat][:a + 1])
        curseur.set_xdata([h / 24, h / 24])
        titre.set_text(f"Jour {int(h // 24) + 1} · {int(h % 24):02d} h")
        bilan.set_text("    |    ".join(f"{e} : {effectifs[e][a]}" for e in COULEURS))
        temps.eventson = False
        temps.set_val(h)
        temps.eventson = True

    def avancer(_):
        if lecture["active"]:
            lecture["heure"] = min(heures[-1], lecture["heure"] + vitesse.val / 10)
            if lecture["heure"] >= heures[-1]:
                lecture["active"] = False
                bouton.label.set_text("Rejouer")
            afficher()
        return points, curseur, titre, bilan, *lignes.values()

    def basculer(_):
        if lecture["heure"] >= heures[-1]:
            lecture["heure"] = 0
            lecture["active"] = True
        else:
            lecture["active"] = not lecture["active"]
        bouton.label.set_text("Pause" if lecture["active"] else "Lecture")
        afficher()
        fig.canvas.draw_idle()

    def aller_a(valeur):
        lecture["heure"] = valeur
        if valeur >= heures[-1]:
            lecture["active"] = False
            bouton.label.set_text("Rejouer")
        elif not lecture["active"]:
            bouton.label.set_text("Lecture")
        afficher()
        fig.canvas.draw_idle()

    bouton.on_clicked.basculer if False else None
    bouton.on_clicked(basculer)
    temps.on_changed(aller_a)
    afficher()
    animation = FuncAnimation(fig, avancer, interval=100, blit=False, cache_frame_data=False)
    # Conserve l'animation et les widgets pendant l'affichage.
    fig._seir_widgets = (animation, bouton, vitesse, temps)
    return fig


def main():
    parser = argparse.ArgumentParser(description="Tableau de bord animé SEIR")
    parser.add_argument("--population", type=int, default=1200)
    parser.add_argument("--jours", type=int, default=90)
    parser.add_argument("--graine", type=int, default=42)
    parser.add_argument("--masques", type=float, default=0.0)
    parser.add_argument("--isolement", type=float, default=0.0)
    parser.add_argument("--fermeture-ecoles", action="store_true")
    args = parser.parse_args()
    if args.population < 1 or args.jours < 1:
        parser.error("La population et le nombre de jours doivent être positifs.")
    p = ParametresSIR(population=args.population, infectes_initiaux=min(100, args.population),
                      proportion_masques=args.masques, proba_isolement=args.isolement,
                      fermeture_ecoles=args.fermeture_ecoles)
    base = construire_modele(p, args.graine)
    modele = ModeleAvecTrace(base.individus, p, args.graine)
    print("Calcul de la simulation…")
    for _ in range(args.jours):
        modele.etape()
    print("Simulation prête.")
    creer_tableau_de_bord(modele)
    plt.show()


if __name__ == "__main__":
    main()


