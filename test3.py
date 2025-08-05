from pynput.keyboard import Key, Listener

def show(key):
    
    pressed_key = str(key).replace("'", "")
    print(" key: ", pressed_key)

    if key == Key.esc:
        # Stop listener
        return False
    elif key == Key.up:
        print("jap")


# Listener
test = 1
test2 = 1
test3 = 1
with Listener(on_press=show) as listener:
    listener.join()