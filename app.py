
from kivy.config import Config

Config.set('graphics', 'width', '360')   # largura típica de celular
Config.set('graphics', 'height', '640')  # altura típica de celular
Config.set('graphics', 'resizable', False) #trava de redicionamento
from telas.criarvagas_screen import CriarVagasScreen
from telas.gerenciarvagas_screen import GerenciarVagasScreen


# Importa as telas
from kivymd.app import MDApp
from kivy.uix.checkbox import CheckBox
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.image import Image
from kivy.uix.behaviors import ButtonBehavior
from kivy.uix.screenmanager import Screen, ScreenManager, ScreenManagerException
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivymd import icon_definitions
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel, MDIcon
from kivymd.uix.button import MDRaisedButton, MDFlatButton
from kivymd.uix.dialog import MDDialog
from kivymd.uix.list import ThreeLineListItem, MDList
from telas.login_screen import LoginScreen
from telas.vagas_screen import VagasScreen
from telas.contrate_screen import ContrateScreen
from telas.perfil_screen import PerfilScreen
from telas.creditos_screen import CreditosScreen
from telas.candidaturas_screen import CandidaturasScreen
from telas.cadastrousuario_screen import CadastrarUsuariosScreen

class MyApp(MDApp):
    usuario_id = None
    dialog = None
    
    def build(self):
        # Carrega todos os arquivos KV
        for tela in ["login_screen", "vagas_screen", "contrate_screen", "perfil_screen", "creditos_screen","gerenciarvagas_screen","criarvagas_screen", "candidaturas_screen", "cadastrousuario_screen"]:
            Builder.load_file(f"kv/{tela}.kv")

        # Configura o gerenciador de telas
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(VagasScreen(name="vagas"))
        sm.add_widget(ContrateScreen(name="contrate"))
        sm.add_widget(PerfilScreen(name="perfil"))
        sm.add_widget(CreditosScreen(name="creditos"))
        sm.add_widget(GerenciarVagasScreen(name='gerenciarvagas'))
        sm.add_widget(CriarVagasScreen(name='criarvagas'))
        sm.add_widget(CandidaturasScreen(name='candidaturas'))
        sm.add_widget(CadastrarUsuariosScreen(name='cadastrousuario'))

        return sm


if __name__ == "__main__":
    MyApp().run()
