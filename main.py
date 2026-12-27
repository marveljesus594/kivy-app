from kivy.app import App
from kivy.lang import Builder

KV = '''
BoxLayout:
    orientation: 'vertical'
    padding: 15
    spacing: 10
    Label:
        text: 'SCARLET V'
        font_size: 35
        color: 1, 0, 0, 1
        size_hint_y: 0.15
    Label:
        id: status_label
        text: 'Scarlet V is OFFLINE\\nPress POWER ON'
        font_size: 20
        size_hint_y: 0.25
    Button:
        id: power_btn
        text: 'POWER ON - WAKE UP SCARLET V'
        size_hint_y: 0.15
        background_color: 1, 0, 0, 1
        on_press: app.toggle_power()
    GridLayout:
        cols: 2
        spacing: 8
        Button:
            text: 'Say Hi'
            on_press: app.talk('hi')
        Button:
            text: 'Motivate me'
            on_press: app.talk('motivate')
        Button:
            text: 'Status Report'
            on_press: app.talk('status')
        Button:
            text: 'Plan My Day'
            on_press: app.talk('plan')
        Button:
            text: 'Focus Mode'
            on_press: app.talk('focus')
        Button:
            text: 'Workout'
            on_press: app.talk('workout')
        Button:
            text: 'Study Mode'
            on_press: app.talk('study')
        Button:
            text: 'Tell a Joke'
            on_press: app.talk('joke')
        Button:
            text: 'Good Night'
            on_press: app.talk('goodnight')
        Button:
            text: 'Good Morning'
            on_press: app.talk('goodmorning')
'''

LINES = {
    "hi": "Hello Sir! Scarlet V is now ONLINE!",
    "motivate": "Sir, your potential is unlimited. Lets conquer today!",
    "status": "All systems 100% Sir. Scarlet V is ready!",
    "plan": "Start with your most important mission first Sir!",
    "focus": "Focus Mode ON Sir. No distractions!",
    "workout": "Time to train Sir! No excuses!",
    "study": "Study Mode ON Sir. 30 mins deep focus!",
    "joke": "Why did Scarlet V upgrade? Because V stands for Victory!",
    "goodnight": "Good night Sir. Scarlet V will guard you!",
    "goodmorning": "Good morning Sir. Shall we begin?",
}

class ScarletApp(App):
    def build(self):
        self.power = False
        return Builder.load_string(KV)
    def toggle_power(self):
        self.power = not self.power
        btn = self.root.ids.power_btn
        label = self.root.ids.status_label
        if self.power:
            btn.text = 'POWER OFF - SLEEP SCARLET V'
            label.text = 'Scarlet V is ONLINE!\\nHello Sir!'
        else:
            btn.text = 'POWER ON - WAKE UP SCARLET V'
            label.text = 'Scarlet V is OFFLINE\\nPress POWER ON'
    def talk(self, key):
        if not self.power:
            self.root.ids.status_label.text = 'First press POWER ON Sir!'
            return
        self.root.ids.status_label.text = 'Scarlet V: ' + LINES[key]

ScarletApp().run()