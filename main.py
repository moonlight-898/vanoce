# Vánoční kód s reakcemi na tlačítka
# Tlačítko A – krátká melodie + přání

def on_button_pressed_a():
    basic.show_icon(IconNames.HAPPY)
    music.play(music.string_playable("E E E - E E E - E G C5 D E -", 120),
        music.PlaybackMode.UNTIL_DONE)
    basic.show_string("Vesele Vanocе!")
input.on_button_pressed(Button.A, on_button_pressed_a)

# Zatřesení – překvapení

def on_gesture_free_fall():
    basic.show_icon(IconNames.SURPRISED)
    music.play(music.built_in_playable_melody(Melodies.BA_DING),
        music.PlaybackMode.UNTIL_DONE)
    basic.show_string("Ho Ho Ho!")
input.on_gesture(Gesture.FREE_FALL, on_gesture_free_fall)

# A + B zároveň – celá Jingle Bells + delší přání

def on_button_pressed_ab():
    basic.show_icon(IconNames.EIGHTH_NOTE)
    music.play(music.string_playable("E E E - E E E - E G C5 D E - " + "F F F F F E E E E D D E D - G - " + "E E E - E E E - E G C5 D E - " + "F F F F F E E E G G F D C5 -",
            120),
        music.PlaybackMode.UNTIL_DONE)
    basic.show_string("Vesele Vanocе!")
    basic.show_string("Stastne a vesele!")
    basic.show_icon(IconNames.HEART)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

# Tlačítko B – jiná část + druhé přání

def on_button_pressed_b():
    basic.show_icon(IconNames.HEART)
    music.play(music.string_playable("F F F F F E E E E D D E D - G -", 120),
        music.PlaybackMode.UNTIL_DONE)
    basic.show_string("Stastne a vesele!")
input.on_button_pressed(Button.B, on_button_pressed_b)

# Start – uvítání
basic.show_icon(IconNames.HAPPY)
music.play(music.built_in_playable_melody(Melodies.POWER_UP),
    music.PlaybackMode.UNTIL_DONE)
basic.show_string("Vanoce!")