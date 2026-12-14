from kivy.app import App
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout

# Set a mobile-like window size for desktop testing
Window.size = (350, 500)

# Kivy UI Design (KV Language)
KV = """
<CalculatorLayout>:
    orientation: "vertical"
    padding: 10
    spacing: 10

    # Display Screen
    TextInput:
        id: display
        text: "0"
        font_size: 48
        halign: "right"
        multiline: False
        readonly: True
        size_hint_y: 0.25
        background_color: (0.15, 0.15, 0.15, 1)
        foreground_color: (1, 1, 1, 1)
        padding: [15, 25]

    # Button Grid
    GridLayout:
        cols: 4
        spacing: 8
        size_hint_y: 0.75

        # Row 1
        Button:
            text: "7"
            font_size: 28
            on_press: root.on_button_press(self.text)
        Button:
            text: "8"
            font_size: 28
            on_press: root.on_button_press(self.text)
        Button:
            text: "9"
            font_size: 28
            on_press: root.on_button_press(self.text)
        Button:
            text: "/"
            font_size: 28
            background_color: (1, 0.6, 0, 1)
            on_press: root.on_button_press(self.text)

        # Row 2
        Button:
            text: "4"
            font_size: 28
            on_press: root.on_button_press(self.text)
        Button:
            text: "5"
            font_size: 28
            on_press: root.on_button_press(self.text)
        Button:
            text: "6"
            font_size: 28
            on_press: root.on_button_press(self.text)
        Button:
            text: "*"
            font_size: 28
            background_color: (1, 0.6, 0, 1)
            on_press: root.on_button_press(self.text)

        # Row 3
        Button:
            text: "1"
            font_size: 28
            on_press: root.on_button_press(self.text)
        Button:
            text: "2"
            font_size: 28
            on_press: root.on_button_press(self.text)
        Button:
            text: "3"
            font_size: 28
            on_press: root.on_button_press(self.text)
        Button:
            text: "-"
            font_size: 28
            background_color: (1, 0.6, 0, 1)
            on_press: root.on_button_press(self.text)

        # Row 4
        Button:
            text: "C"
            font_size: 28
            background_color: (0.8, 0.2, 0.2, 1)
            on_press: root.clear_display()
        Button:
            text: "0"
            font_size: 28
            on_press: root.on_button_press(self.text)
        Button:
            text: "."
            font_size: 28
            on_press: root.on_button_press(self.text)
        Button:
            text: "+"
            font_size: 28
            background_color: (1, 0.6, 0, 1)
            on_press: root.on_button_press(self.text)

    # Row 5: Full-width Equals Button
    Button:
        text: "="
        font_size: 32
        size_hint_y: 0.15
        background_color: (0.2, 0.7, 0.3, 1)
        on_press: root.calculate_result()
"""

Builder.load_string(KV)


class CalculatorLayout(BoxLayout):

    def on_button_press(self, value):
        current = self.ids.display.text

        # Reset if starting from 0 or an Error message
        if current == "0" or current == "Error":
            if value in ["+", "-", "*", "/"]:
                self.ids.display.text = "0" + value
            else:
                self.ids.display.text = value
        else:
            # Prevent typing two operators in a row (e.g., "++" or "+*")
            if current[-1] in ["+", "-", "*", "/"] and value in [
                "+",
                "-",
                "*",
                "/",
            ]:
                self.ids.display.text = current[:-1] + value
            else:
                self.ids.display.text += value

    def clear_display(self):
        self.ids.display.text = "0"

    def calculate_result(self):
        expression = self.ids.display.text
        try:
            # Evaluate the math expression and format cleanly
            result = eval(expression)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            self.ids.display.text = str(result)
        except Exception:
            self.ids.display.text = "Error"


class CalculatorApp(App):

    def build(self):
        self.title = "Kivy Calculator"
        return CalculatorLayout()


if __name__ == "__main__":
    CalculatorApp().run()
