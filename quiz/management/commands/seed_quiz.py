from django.core.management.base import BaseCommand

from quiz.models import Category, Choice, Question


DATA = {
    "Sciences": {
        "description": "Questions de culture scientifique générale.",
        "questions": [
            ("easy", "Quelle planète est connue comme la planète rouge ?", ["Mars", "Vénus", "Jupiter", "Mercure"], 0),
            ("easy", "Combien d'états possède l'eau dans le programme scolaire classique ?", ["Deux", "Trois", "Quatre", "Cinq"], 1),
            ("medium", "Quel gaz les plantes absorbent-elles pendant la photosynthèse ?", ["Oxygène", "Azote", "Dioxyde de carbone", "Hydrogène"], 2),
            ("medium", "Quelle particule porte une charge négative ?", ["Proton", "Neutron", "Electron", "Photon"], 2),
            ("hard", "Quel scientifique a formulé les lois du mouvement classiques ?", ["Newton", "Einstein", "Curie", "Darwin"], 0),
            ("hard", "Quel est l'ordre de grandeur de la vitesse de la lumière dans le vide ?", ["300 000 km/s", "30 000 km/s", "3 000 km/s", "300 km/s"], 0),
        ],
    },
    "Informatique": {
        "description": "Bases de programmation, web et systèmes.",
        "questions": [
            ("easy", "Que signifie HTML ?", ["HyperText Markup Language", "High Transfer Machine Logic", "Home Tool Markup List", "Hyperlink Text Mode"], 0),
            ("easy", "Quel langage est souvent utilisé avec Django ?", ["Python", "C++", "Swift", "Kotlin"], 0),
            ("medium", "Quelle commande applique les migrations Django ?", ["runserver", "migrate", "collectstatic", "startapp"], 1),
            ("medium", "Quel protocole sécurise HTTP avec chiffrement ?", ["FTP", "SSH", "HTTPS", "SMTP"], 2),
            ("hard", "Quel concept permet d'isoler les dépendances Python d'un projet ?", ["Virtualenv", "Compiler", "Kernel", "Thread"], 0),
            ("hard", "Dans SQL, quelle clause filtre les résultats agrégés ?", ["WHERE", "ORDER BY", "HAVING", "LIMIT"], 2),
        ],
    },
    "Culture générale": {
        "description": "Histoire, géographie et faits du monde.",
        "questions": [
            ("easy", "Quelle est la capitale du Maroc ?", ["Casablanca", "Rabat", "Marrakech", "Fès"], 1),
            ("easy", "Combien de continents compte-t-on généralement ?", ["Cinq", "Six", "Sept", "Huit"], 2),
            ("medium", "Qui a peint La Joconde ?", ["Picasso", "Van Gogh", "Leonard de Vinci", "Monet"], 2),
            ("medium", "Quel océan borde l'ouest du Maroc ?", ["Atlantique", "Indien", "Arctique", "Pacifique"], 0),
            ("hard", "En quelle année l'ONU a-t-elle été fondée ?", ["1919", "1945", "1957", "1991"], 1),
            ("hard", "Quelle civilisation a construit Machu Picchu ?", ["Maya", "Aztèque", "Inca", "Romaine"], 2),
        ],
    },
    "Mathématiques": {
        "description": "Calcul, logique et raisonnement numérique.",
        "questions": [
            ("easy", "Combien font 8 x 7 ?", ["48", "54", "56", "64"], 2),
            ("easy", "Quelle figure possède trois côtés ?", ["Carré", "Triangle", "Cercle", "Rectangle"], 1),
            ("medium", "Quelle est la racine carrée de 144 ?", ["10", "11", "12", "14"], 2),
            ("medium", "Si x + 5 = 12, quelle est la valeur de x ?", ["5", "6", "7", "8"], 2),
            ("hard", "Quelle est la valeur de pi arrondie à deux décimales ?", ["3,12", "3,14", "3,16", "3,18"], 1),
            ("hard", "Combien de degrés mesure la somme des angles d'un triangle ?", ["90", "180", "270", "360"], 1),
        ],
    },
    "Histoire": {
        "description": "Evénements, personnages et grandes périodes historiques.",
        "questions": [
            ("easy", "Qui était le premier président des Etats-Unis ?", ["George Washington", "Abraham Lincoln", "Thomas Jefferson", "John Adams"], 0),
            ("easy", "Les pyramides de Gizeh se trouvent dans quel pays ?", ["Grèce", "Egypte", "Italie", "Mexique"], 1),
            ("medium", "En quelle année la Seconde Guerre mondiale s'est-elle terminée ?", ["1939", "1942", "1945", "1950"], 2),
            ("medium", "Quel mur est tombé en 1989 ?", ["Mur de Berlin", "Mur d'Hadrien", "Grande Muraille", "Mur des Lamentations"], 0),
            ("hard", "Quelle révolution a commencé en 1789 ?", ["Révolution russe", "Révolution française", "Révolution industrielle", "Révolution américaine"], 1),
            ("hard", "Quel empire avait Constantinople pour capitale ?", ["Empire romain d'Orient", "Empire ottoman", "Empire perse", "Empire carolingien"], 0),
        ],
    },
    "Géographie": {
        "description": "Pays, capitales, reliefs et repères du monde.",
        "questions": [
            ("easy", "Quel est le plus grand océan du monde ?", ["Atlantique", "Pacifique", "Indien", "Arctique"], 1),
            ("easy", "Quelle est la capitale de la France ?", ["Paris", "Lyon", "Marseille", "Nice"], 0),
            ("medium", "Quel fleuve traverse l'Egypte ?", ["Amazone", "Nil", "Danube", "Mékong"], 1),
            ("medium", "Quel pays a Tokyo pour capitale ?", ["Chine", "Corée du Sud", "Japon", "Thaïlande"], 2),
            ("hard", "Quel est le plus haut sommet du monde ?", ["K2", "Everest", "Kilimandjaro", "Mont Blanc"], 1),
            ("hard", "Dans quel continent se trouve le désert d'Atacama ?", ["Afrique", "Asie", "Amérique du Sud", "Australie"], 2),
        ],
    },
    "Sport": {
        "description": "Règles, compétitions et grands moments sportifs.",
        "questions": [
            ("easy", "Combien de joueurs une équipe de football aligne-t-elle sur le terrain ?", ["9", "10", "11", "12"], 2),
            ("easy", "Quel sport utilise une raquette et un volant ?", ["Tennis", "Badminton", "Basketball", "Handball"], 1),
            ("medium", "Combien de points vaut un panier derrière la ligne à trois points au basket ?", ["1", "2", "3", "4"], 2),
            ("medium", "Quelle compétition de football se joue tous les quatre ans entre nations ?", ["Ligue des champions", "Coupe du monde", "Super Bowl", "Roland-Garros"], 1),
            ("hard", "Dans quel sport parle-t-on de Grand Chelem ?", ["Tennis", "Natation", "Boxe", "Cyclisme"], 0),
            ("hard", "Quelle ville a accueilli les Jeux olympiques d'été de 2012 ?", ["Pékin", "Rio", "Londres", "Tokyo"], 2),
        ],
    },
    "Cinéma": {
        "description": "Films, réalisateurs, personnages et culture cinéma.",
        "questions": [
            ("easy", "Quel animal est Simba dans Le Roi Lion ?", ["Tigre", "Lion", "Panthère", "Guépard"], 1),
            ("easy", "Quel objet permet de filmer une scène ?", ["Caméra", "Micro-onde", "Scanner", "Imprimante"], 0),
            ("medium", "Qui a réalisé Titanic ?", ["James Cameron", "Steven Spielberg", "Christopher Nolan", "Martin Scorsese"], 0),
            ("medium", "Dans quel film trouve-t-on le personnage de Dark Vador ?", ["Star Wars", "Avatar", "Matrix", "Gladiator"], 0),
            ("hard", "Quel film a remporté l'Oscar du meilleur film en 2020 ?", ["1917", "Parasite", "Joker", "Once Upon a Time in Hollywood"], 1),
            ("hard", "Quel réalisateur est associé au film Inception ?", ["Denis Villeneuve", "Christopher Nolan", "Ridley Scott", "Peter Jackson"], 1),
        ],
    },
}


class Command(BaseCommand):
    help = "Create sample quiz categories, questions, and choices."

    def handle(self, *args, **options):
        for category_name, category_data in DATA.items():
            category, _ = Category.objects.get_or_create(
                name=category_name,
                defaults={"description": category_data["description"]},
            )
            for difficulty, text, choices, correct_index in category_data["questions"]:
                question, _ = Question.objects.get_or_create(
                    category=category,
                    difficulty=difficulty,
                    text=text,
                    defaults={"time_limit_seconds": 30},
                )
                if not question.choices.exists():
                    for index, choice_text in enumerate(choices):
                        Choice.objects.create(
                            question=question,
                            text=choice_text,
                            is_correct=index == correct_index,
                        )
        self.stdout.write(self.style.SUCCESS("Sample quiz data created."))
