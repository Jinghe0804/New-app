from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window

class NotesScreen(Screen):
   def __init__(self, **kwargs):
       super().__init__(**kwargs)
       vl = BoxLayout(orientation = "vertical")
       text = Label(text = 'Simple Notes', font_size = 24, size_hint = (1, 0.3))
       note = TextInput(
        multiline = True,
        font_size = 20,
        size_hint = (1, 0.7),
        hint_text = "Write your notes here..."
       )
       save_button = Button(text = 'Save')
       load_button = Button(text = 'Load')
       clear_button = Button(text = 'Clear')
       nextpage = Button(text = 'Next page')
       nextpage.bind(on_press = self.go_to_about)

       hl = BoxLayout(size_hint = (1, 0.2), spacing = 10)
       hl.add_widget(save_button)
       hl.add_widget(load_button)
       hl.add_widget(clear_button)
       hl.add_widget(nextpage)

       vl.add_widget(text)
       vl.add_widget(note)
       vl.add_widget(hl)

       self.add_widget(vl)
    
   def go_to_about(self, instance):

        self.manager.current = "about"
	# add your code here for the Notes screen


class AboutScreen(Screen):
   def __init__(self, **kwargs):
       super().__init__(**kwargs)
       vl = BoxLayout(orientation = 'vertical')
       title = Label(text = "About this App", font_size = 32, size_hint = (1, 0.2))
       about = Label(
           text = """How to use:
Save = store your note
Load = read saved note
Clear = empty text box""",
            font_size = 20
       )
       Back = Button(text = 'Back to Notes', size_hint = (1, 0.3))
       Back.bind(on_press = self.go_to_notes)
       
       vl.add_widget(title)
       vl.add_widget(about)
       vl.add_widget(Back)

       self.add_widget(vl)
   def go_to_notes(self, instance):

       self.manager.current = "notes"

	# add your code here for the About screen


class NoteApp(App):
   def build(self):
       Window.size = (360, 640)  # Mobile-like window size
       sm = ScreenManager()
       sm.add_widget(NotesScreen(name="notes"))
       sm.add_widget(AboutScreen(name="about"))
       return sm


NoteApp().run()
