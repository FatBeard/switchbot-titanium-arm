# Installing the titanium arm

This procedure follows Alumania's teardown guide, adapted for the titanium arm:
https://alumania.net/info/diy/スイッチボットの押せないアームを交換手順/36335/

It applies to the original battery-powered SwitchBot Bot. It is not an official SwitchBot procedure, and you do it at your own risk. Opening the case almost certainly voids any warranty.

## Why the arm breaks

Alumania's explanation, which they say is a guess: on each press the arm rotates past 90°, and nothing senses the end of travel. The motor stalls against the button until it reaches its torque limit. That loads the arm's shaft socket every time. After about 2–3 years at 1–2 presses a day, the plastic cracks around the shaft, and the Bot stops pressing even though the motor still runs.

Before you start, wiggle the arm by hand. If it isn't cracked near the shaft, something else is probably wrong, and a new arm may not fix it.

## Tools

- A small flat-blade screwdriver, or better a plastic pry tool or spudger, for easing parts over the case's internal catches.
- A small screwdriver for the 3 screws that hold the second circuit board.
- Optionally, a fine needle file, only if the socket is tight (see [fit-and-tolerance.md](fit-and-tolerance.md)).

## Disassembly

1. **Take the Bot down and open the cover.**
2. **Remove the battery.** Do this before touching anything else inside.
3. **Remove the white plastic frame.** It hooks over small bumps inside the case. Lever it gently over them with the flat screwdriver or pry tool.
4. **Unplug the motor connector from the first board.** Pull it straight out. It has no latch.
5. **Separate the two boards.** The first board is stuck to the second with double-sided tape only. Peel them apart slowly and don't flex the boards.
6. **Remove the second board.** It is held by 3 screws.
7. **Lift out the motor and gearbox.** Don't yank it straight out. Lift the left and right sides a little at a time with the screwdriver, because parts of it catch on the case. You don't need to take the motor or gearbox apart.
8. **Pull the old arm off the output shaft.** A cracked arm often comes away with the motor assembly or slides straight off.

## Fitting the titanium arm

9. **Clean the shaft.** Wipe off any plastic fragments or grease so nothing sits between the shaft and the socket.
10. **Line up the flats.** The output shaft is D-shaped, round with one flat side, and so is the arm's socket. The arm only goes on when the two flats line up.
11. **Fit it the same way round as the original arm**, with the T-shaped pull notch at the free end. Compare with [installed-angle.jpg](../images/installed-angle.jpg) and [installed.jpg](../images/installed.jpg).
12. **Press it on squarely.** Hold the gearbox, not the motor can, and push the arm along the shaft with steady, even pressure.
    - The fit is snug by design. With only 0.025 mm of clearance per side, it should go on firmly but without real force.
    - **Don't hammer it or force it.** Titanium doesn't flex like the original plastic, so any force goes straight into the gearbox.
    - If it won't go on, stop and see [fit-and-tolerance.md](fit-and-tolerance.md).
13. **Check it doesn't wobble along the shaft.** This arm has no collar, unlike the original. In testing it stayed put without one.
14. **Set the angle for reassembly.** If you need to, turn the shaft gently by hand so the arm sits where it can clear the case opening.

## Reassembly

15. **Refit the motor assembly.** The arm and shaft are wider than the gap, so ease the case open very slightly while you push the assembly straight in. **Don't crack the case.**
16. **Refit the second board** with its 3 screws.
17. **Stick the first board back** onto the second with its tape. If the tape has lost its grip, replace it with thin double-sided tape.
18. **Reconnect the motor connector.**
19. **Refit the white frame and the battery**, then close the cover.

## Testing

20. **Run it from the app before remounting.** Before sticking the Bot back in place, trigger it from the SwitchBot app a few times. Check that the arm swings freely, doesn't rub on the case, and returns to rest.
21. **Remount and test on the real switch or button.** Make sure it presses fully. This arm has been tested as a push button only. If you use the Add-on pull string, check that it hooks into the notch, and inspect the string regularly: the titanium notch edges may cut through it over time.

<!-- TODO(user): add or correct anything you did differently, e.g. how the cover opened and the screwdriver type and size. -->
