# resolucion provisional para pruebas
from kivy.config import Config
Config.set('graphics', 'width', '480')
Config.set('graphics', 'height', '800')
Config.set('graphics', 'resizable', True)

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.videoplayer import VideoPlayer
from kivy.clock import Clock
from kivy.lang import Builder


# -----------------------------
#   PANTALLAS
# -----------------------------

class VideoInicio(Screen):
    def on_enter(self):
        # Reproduce el video automáticamente
        self.video = VideoPlayer(
            source="assets/video/inicio.mp4",
            state="play",
            options={'eos': 'stop'},
            allow_fullscreen=False,
            size_hint=(1, 1),
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )
        self.add_widget(self.video)

        # Cuando pasen 6 segundos, cambia de pantalla
        Clock.schedule_once(self.fin_video, 6)

    def fin_video(self, *args):
        self.remove_widget(self.video)
        self.manager.current = "menu"


class Menu(Screen):
    pass


class SeleccionTrivial(Screen):
    pass


class Formulario(Screen):
    pass


class Trivial(Screen):
    pass


class TrivialHistorico(Screen):

    def on_enter(self):
        # Estado inicial
        self.ids.texto_bienvenida.opacity = 1
        self.ids.selector_niveles.opacity = 0
        self.ids.botones_niveles.opacity = 0

        # Después de 3 segundos, mostrar selector
        Clock.schedule_once(self.mostrar_selector, 3)

    def mostrar_selector(self, dt):
        self.ids.texto_bienvenida.opacity = 0
        self.ids.selector_niveles.opacity = 1
        self.ids.botones_niveles.opacity = 1

class PantallaPreguntas(Screen):
    preguntas = []  # aquí guardaremos el bloque de 20 preguntas
    indice = 0      # pregunta actual

    def on_enter(self):
        # Mostrar la primera pregunta
        if self.preguntas:
            self.mostrar_pregunta()

    def mostrar_pregunta(self):
        pregunta = self.preguntas[self.indice]
        self.ids.texto_pregunta.text = pregunta["pregunta"]

        # Cargar opciones
        opciones = pregunta["opciones"]
        self.ids.boton1.text = opciones[0]
        self.ids.boton2.text = opciones[1]
        self.ids.boton3.text = opciones[2]
        self.ids.boton4.text = opciones[3]


# -----------------------------
#   GESTOR DE PANTALLAS
# -----------------------------

class GestorPantallas(ScreenManager):
    pass


# -----------------------------
#   APP PRINCIPAL
# -----------------------------

class MiApp(App):
    def build(self):
        return Builder.load_file("pantallas.kv")
    def cargar_preguntas(self, screen):
        print("Aqui irian las preguntas de la pantalla: " + str(screen))
        return


if __name__ == "__main__":
    MiApp().run()
