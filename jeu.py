from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import random, json, os

# ASCII art pou ti moun nan
HANGMANPICS = [
    r'''
    +---+
    |   |
        |
        |
        |      
        |
        |
===========''',
    r'''
    +---+
    |   |
    O   |
        |
        |
        |
===========''',
    r'''
    +---+
    |   |
    O   |
    |   |
        |
        |
===========''',
    r'''
    +---+
    |   |
    O   |
   /|   |
        |
        |
===========''',
    r'''
    +---+
    |   |
    O   |
   /|\  |
        |
        |
===========''',
    r'''
    +---+
    |   |
    O   |
   /|\  |
   /    |
        |
===========''',
    r'''
    +---+
    |   |
    O   |
   /|\  |
   / \  |
        |
==========='''
]

SAVE_FILE = "save.json"

# Fonksyon pou chaje diksyonè mo yo
def charger_mots():
    try:
        with open("bib_mots.txt", "r", encoding="utf-8") as f:
            return [line.strip().lower() for line in f if line.strip()]
    except FileNotFoundError:
        return [
    "abraham", "sara", "isaak", "jakòb", "josef", "moiz", "aaron", "miryam",
    "davi", "salomon", "samiyèl", "eli", "elize", "ezayi", "jeremi", "ezekyèl",
    "daniyèl", "ozey", "joèl", "amòs", "abdyas", "jonas", "mikas", "naoum",
    "abakouk", "sofoni", "aje", "zakari", "malachi", "jezi", "mari", "jozèf",
    "jan", "pyè", "jak", "andrè", "filip", "natanyèl", "tomas", "matye",
    "bartèlmi", "jidas", "pòl", "barnabas", "timote", "tit", "filemon", "apolòs",
    "silas", "kornèy", "estèvèn", "filip evanjelis", "lik", "mark", "lazar",
    "mart", "mari magdala", "zache", "nikodèm", "samariten", "sentiryonn",
    "pons pilat", "erod", "kaifas", "ananias", "safira", "gamalyèl", "eliab",
    "kaleeb", "josye", "debòra", "jideyon", "samson", "delila", "rout",
    "naomi", "estè", "madi", "elizabèt", "zakari prèt", "jòn batist",
    "mari klèopas", "klèopas", "simon siren", "barabas", "jefo", "korach",
    "miriyam", "rebeka", "leya", "rachèl", "benjamen", "efraim", "manase",
    "gad", "dan", "levi", "ruben", "simyon", "zabilon", "asher", "naphtali",
    "amalèk", "filisten", "moabit", "edomit", "kanaran", "jeriko", "betleyèm",
    "nazaret", "jerizalèm", "jideya", "galile", "samari", "betani", "kafanahòm",
    "jordàn", "golgota", "sinayi", "egipt", "babylòn", "niniv", "damas",
    "antwòch", "lavodis", "efèz", "filip", "tesalonik", "korent", "lavil ròm",
    "kretyen", "jwif", "pès", "grèk", "senedrin", "farizyen", "sadyiseyen",
    "doktrin", "pwofèt", "apot", "disip", "evanjil", "bonnouvèl", "lòd",
    "lalwa", "konvenan", "grenn lafwa", "lespri sen", "sajès", "konfyans",
    "padon", "lapriyè", "glwa", "mizèrikòd", "delivrans", "benediksyon",
    "salitasyon", "adorasyon", "selebrasyon", "sakrifis", "ofrann", "dizyèm",
    "benyen", "labatèm", "peche", "konfesyon", "sove", "sali", "lavi etènèl",
    "paradi", "lanfè", "syèl", "syon", "twòn", "alyans", "legliz", "pastè",
    "anj", "demon", "satan", "dyab", "mèsi", "amèn", "alelouya", "ozanna",
    "lapenn", "rekonsilyasyon", "lajwa", "lapè", "lanmou", "verite", "lespwa"
]

MOTS = charger_mots()


class PenduGame(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)

        # Info jwè
        self.nom_jwe = ""
        self.score = 0
        self.mots_trouve = []

        # Tcheke si gen fichye save
        if os.path.exists(SAVE_FILE):
            self.load_game()
            self.start_game(None, deja_chaje=True)
        else:
            # Premye fwa: mande non
            self.label_intro = Label(text="Antre non ou pou kòmanse:", font_size=25)
            self.input_nom = TextInput(multiline=False, size_hint=(1, 0.2))
            self.btn_nom = Button(text="Kòmanse jwèt", size_hint=(1, 0.3))
            self.btn_nom.bind(on_press=self.start_game)

            self.add_widget(self.label_intro)
            self.add_widget(self.input_nom)
            self.add_widget(self.btn_nom)

    def start_game(self, instance, deja_chaje=False):
        if not deja_chaje:  # si se premye fwa sèlman
            self.nom_jwe = self.input_nom.text.strip() or "Jwè san non"

        # Netwaye ekran an
        self.clear_widgets()

        # Widgets prensipal
        self.label_jwe = Label(text=f"Jwè: {self.nom_jwe} | Score: {self.score}", font_size=20)
        self.label_hangman = Label(text=HANGMANPICS[0], font_size=18)
        self.label_mot = Label(text="", font_size=40)
        self.label_vi = Label(text="", font_size=25)
        self.label_msg = Label(text="", font_size=20)
        self.label_liste = Label(text="Mo ou jwenn yo: " + ", ".join(self.mots_trouve), font_size=18)

        self.input_lettre = TextInput(multiline=False, size_hint=(1, 0.2))
        self.btn_valider = Button(text="Verifye", size_hint=(1, 0.3))
        self.btn_valider.bind(on_press=self.check_lettre)

        self.add_widget(self.label_jwe)
        self.add_widget(self.label_hangman)
        self.add_widget(self.label_mot)
        self.add_widget(self.label_vi)
        self.add_widget(self.label_msg)
        self.add_widget(self.input_lettre)
        self.add_widget(self.btn_valider)
        self.add_widget(self.label_liste)

        self.new_word()

    def new_word(self):
        self.mot_mystere = random.choice(MOTS)
        self.mot_visible = ["*"] * len(self.mot_mystere)
        self.vi = 7
        self.label_mot.text = "".join(self.mot_visible)
        self.label_vi.text = f"Vi : {self.vi}"
        self.label_hangman.text = HANGMANPICS[0]
        self.label_msg.text = "Devine yon lèt"
        self.btn_valider.disabled = False
        self.save_game()  # sove chak nouvo mo

    def check_lettre(self, instance):
        lettre = self.input_lettre.text.strip().lower()
        self.input_lettre.text = ""

        if len(lettre) != 1:
            self.label_msg.text = "Antre yon sèl lèt!"
            return

        if lettre in self.mot_mystere:
            for i, c in enumerate(self.mot_mystere):
                if c == lettre:
                    self.mot_visible[i] = lettre
            self.label_mot.text = "".join(self.mot_visible)
        else:
            self.vi -= 1
            self.label_vi.text = f"Vi : {self.vi}"
            self.label_hangman.text = HANGMANPICS[6 - self.vi]

        # Verifye fini
        if "".join(self.mot_visible) == self.mot_mystere:
            self.label_msg.text = "🏆 Ou jwenn mo a!"
            self.score += 1
            self.mots_trouve.append(self.mot_mystere)
            self.label_jwe.text = f"Jwè: {self.nom_jwe} | Score: {self.score}"
            self.label_liste.text = "Mo ou jwenn yo: " + ", ".join(self.mots_trouve)
            self.save_game()
            self.new_word()
        elif self.vi == 0:
            self.label_msg.text = f"😢 Ou pèdi! Mo a te: {self.mot_mystere}"
            self.save_game()
            self.new_word()

    # ---- Fonksyon Save & Load ----
    def save_game(self):
        data = {
            "nom": self.nom_jwe,
            "score": self.score,
            "mots": self.mots_trouve
        }
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_game(self):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            self.nom_jwe = data.get("nom", "Jwè san non")
            self.score = data.get("score", 0)
            self.mots_trouve = data.get("mots", [])


class PenduApp(App):
    def build(self):
        return PenduGame()


if __name__ == "__main__":
    PenduApp().run()