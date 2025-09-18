from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import random

class PenduGame(BoxLayout):
    def _init_(self, **kwargs):
        super()._init_(orientation="vertical", **kwargs)

        self.mots = ["xiodix", "keno", "lee"]
        self.mot_mystere = random.choice(self.mots)
        self.mot_visible = ["*"] * len(self.mot_mystere)
        self.nb_vies = 7

        self.label = Label(text="Mot: " + "".join(self.mot_visible))
        self.add_widget(self.label)

        self.input = TextInput(hint_text="Antre yon lèt", multiline=False)
        self.add_widget(self.input)

        self.btn = Button(text="Eseye")
        self.btn.bind(on_press=self.check_letter)
        self.add_widget(self.btn)

        self.status = Label(text=f"Vies: {self.nb_vies}")
        self.add_widget(self.status)

    def check_letter(self, instance):
        lettre = self.input.text.lower().strip()
        self.input.text = ""  # efase apre chak esè

        if lettre in self.mot_mystere:
            for i, c in enumerate(self.mot_mystere):
                if c == lettre:
                    self.mot_visible[i] = lettre
        else:
            self.nb_vies -= 1

        if "".join(self.mot_visible) == self.mot_mystere:
            self.status.text = "🎉 Ou genyen!"
            self.btn.disabled = True
        elif self.nb_vies == 0:
            self.status.text = f"❌ Ou pèdi! Mot la te: {self.mot_mystere}"
            self.btn.disabled = True
        else:
            self.label.text = "Mot: " + "".join(self.mot_visible)
            self.status.text = f"Vies: {self.nb_vies}"

class Pendu(App):
    def build(self):
        return PenduGame()

if __name__ == "__main__":
    Pendu().run()