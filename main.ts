// Vánoční kód s reakcemi na tlačítka
// Tlačítko A – krátká melodie + přání
input.onButtonPressed(Button.A, function () {
    basic.showIcon(IconNames.Happy)
    music.play(music.stringPlayable("E E E - E E E - E G C5 D E -", 120), music.PlaybackMode.UntilDone)
    basic.showString("Vesele Vanocе!")
})
// Zatřesení – překvapení
input.onGesture(Gesture.TiltLeft, function () {
    basic.showIcon(IconNames.Surprised)
    music.play(music.builtInPlayableMelody(Melodies.BaDing), music.PlaybackMode.UntilDone)
    basic.showString("Ho Ho Ho!")
})
// A + B zároveň – celá Jingle Bells + delší přání
input.onButtonPressed(Button.AB, function () {
    basic.showIcon(IconNames.EighthNote)
    music.play(music.stringPlayable("E E E - E E E - E G C5 D E - " + "F F F F F E E E E D D E D - G - " + "E E E - E E E - E G C5 D E - " + "F F F F F E E E G G F D C5 -", 120), music.PlaybackMode.UntilDone)
    basic.showString("Vesele Vanocе!")
    basic.showString("Stastne a vesele!")
    basic.showIcon(IconNames.Heart)
})
// Tlačítko B – jiná část + druhé přání
input.onButtonPressed(Button.B, function () {
    basic.showIcon(IconNames.Heart)
    music.play(music.stringPlayable("F F F F F E E E E D D E D - G -", 120), music.PlaybackMode.UntilDone)
    basic.showString("Stastne a vesele!")
})
// Start – uvítání
basic.showIcon(IconNames.Happy)
music.play(music.builtInPlayableMelody(Melodies.PowerUp), music.PlaybackMode.UntilDone)
basic.showString("Vanoce!")
