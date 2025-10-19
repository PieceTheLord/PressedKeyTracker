import keyboard
import flet as ft
import threading


class UI:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Keyboard Tracker"
        self.page.vertical_alignment = ft.MainAxisAlignment.CENTER
        self.page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.page.add(ft.Text("Press Any Key"))
        self.lv = ft.ListView([])
        self.page.add(self.lv)


class KeyboardTracker:
    def __init__(self, ui: UI):
        self.ui = ui

    def on_key_event(self, event):
        """Prints the key pressed or released."""
        if event.event_type == keyboard.KEY_DOWN:
            print(f"Key Pressed: {event.name}")
        elif event.event_type == keyboard.KEY_UP:
            self.ui.lv.controls.append(ft.Text(f"Key Released: {event.name}"))
            self.ui.page.update()
            print(f"Key Released: {event.name}")

    def main(self):
        """Main function to start tracking keyboard events."""
        print("Tracking keyboard events. Press Ctrl+C to exit.")
        try:
            keyboard.hook(self.on_key_event)
            keyboard.wait()  # Keep the script running until a specific key is pressed
        except KeyboardInterrupt:
            print("\nExiting program.")
        finally:
            keyboard.unhook_all()

    def startTracker(self):
        tracker = threading.Thread(target=self.main, daemon=True)
        tracker.start()




def main(page: ft.Page):
    ui = UI(page)
    keyboardTracker = KeyboardTracker(ui)
    keyboardTracker.startTracker()



if __name__ == "__main__":
    ft.app(target=main)
