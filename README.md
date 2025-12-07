# COMP-1510-202530 TERM-PROJECT

## YOUR NAME:

Finn Wylie

## YOUR STUDENT NUMBER:

A01455692

## YOUR GITHUB NAME:

FinnWylie

## INSTRUCTIONS:

1. Open terminal.
2. Go to terminal settings \(cmd + ,).
3. Drag and drop map.terminal in to the profile display on the right.
4. Open a terminal window with the profile 'Map' **DO NOT RESIZE THIS WINDOW** \(feel free to move it as you wish).
5. In the map window navigate to the location of this project. (the text cursor is the same colour as the background)
6. In the map terminal window run display_map.py \(this is an auto refreshing map that updates every few seconds).
   Its use is optional, but I highly recommend it.
7. Open a second terminal window in the profile of your choice.
8. Resize the window to over 100 characters wide and 40 tall.
9. Navigate to the location of this project.
10. Run game.py from the terminal.

## Helpful Information:

- Don't skip the tutorial the first time you run the game. \(The same text is located further down this file for
  easy reading)
- The game is not very forgiving, it was designed for the player to avoid obstacles and enemies. As well as likely
  requiring a few runs. \(I don't suggest going off the board)
- The game *is* beatable at "level 3", however you will be led to the boss as you complete more missions/trips.
- ./text_files/factions_map.txt is a visual display of who controls what area \(& in turn chance if pirate attack).
  I don't suggest viewing this file until after the game has been beaten.
- Line 24 of combat.py is the variable that controls the time for input during combat. Default value is 2.1 seconds,
  if you would like/need to change this timing window, feel free.

## Required information:

| Requirement                                              | Location                                                                                              |
|----------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| **List and/or dictionary comprehensions used correctly** | `story_text_output.py` line 20: `tutorial_lines_list = [_ for _ in tutorial_text.read().split("\n")]` |
| **Selection using if-statements**                        | `actions.py` line 28: `if action_type == 'general':`                                                  |
| **Repetition using for-loop and/or while loop**          | `combat.py` line 70: `while counter < difficulty:`                                                    |
| **Membership operator used correctly**                   | `actions.py` line 31: `if 'spaceport' in board[(character['location'])]:`                             |
| **Range function used correctly**                        | `movement.py` line 29: `for each_space_moved in range(1, character['speed'] + 1):`                    |
| **One or more functions from itertools**                 | `combat.py` line 3: `from itertools import cycle` used in `boss_order()` function line 143            |
| **Random module used correctly**                         | `combat.py` line 2: `import random` used in line 58: `random.randint(1, 2)`                           |
| **All output nicely formatted**                          | `story_text_output.py` line 49: `print("-" * 100, "\n")` creates separator lines                      |

## Info about places

\(left to right, top to bottom)

- Calypso Station - (3, 0) - Huge colonial ship transformed into an outpost, visually striking, large military presence.
- Pallas - (17, 1) - Deep into outlaw territory, said to be the main hub of activity and only place pirates work
  together.
- Iris - (9, 4) - Small hot jupiter, not habitable, on the edge of neutral territory.
- Notus - (2, 8) - Earth-sized terrestrial planet, no atmosphere to speak of, but has a habitable moon.
    - Maia (Moon) - (0, 7) - Large moon, a lot of tiny flora, low oxygen atmosphere, large research base is the main
      city.
- Vesta - (12, 13) - Tiny terrestrial planet close to the sun with a subterranean city, has an active surface lava flow.
- Sors - (2, 16) - Gorgeous ocean planet with rings, huge economy stemming from the vast seaweed exports.
- Molae - (16, 17) - Super-earth, prime location for farming, people live in the main city or in the middle of nowhere.
    - Theia (Moon) - (14, 18) - Small moon with domed & underground cities, hub for mercenaries and traders.

![art.png](maps/art.png)

## The Tutorial Text:

Whenever you encounter text like this, it will print line by line. To go to the next line press return.
Nice! If you happen to input any text before pressing return, it won't break anything.
However, sometimes the game will ask if you want to skip a text scene.
If you don't want to skip it, then make sure to only press return and nothing else.
Some text will have paragraph breaks in it like this next line. Just press return twice.

You get it.
Extended messages will always end with a line of dashes, so you will know when the text is over.

When the game mentions an input it will be in quotations.
You do not need to type these quotation marks, just the word contained within.
Example: Type 'help' to get information on actions you can do.

Movement:
Change your direction by typing 'north', 'south', 'east', or 'west'
Then change your speed by entering 'speed' and at the next prompt enter an integer from 0 to your max speed (inclusive).
Your starting max speed is 2.

To change directions, or take ANY action other than changing your speed, your speed MUST be set to 0.

Underspace:
You will be directed on this later in the game.

Combat:
Several enemies/pirates will come at you quickly. You will only have a short amount of time to choose the
weapon attack them with.

If a boxy ship comes at you, and they're shooting a bunch of bullets, that means that they are probably pretty
heavily armored, so your laser won't do much.
It's best to use your guns against them by typing: 'guns' \(without the quotation marks)

There are some ships that are longer, and more rounded. These are ones with shields.
Your bullets will never be able to pierce them, but your laser will be very effective.
Use your laser by typing: 'laser' \(without the quotation marks)

In both situations, you won't have much time to respond, around two seconds.

When you are in Empire space, you won't have to worry much about running into pirates.
However, if you decide to wander towards the north-west side of the system,
it will increase your chances of running into them.

Important Info:
Type 'help' \(without the quotation marks) at anytime to get a list of possible actions.
There is some stuff that you might want to write down, feel free to do so.
If you die, that's ok! Remember your ship is underspace capable.
Your speed MUST be 0 to take actions that are not speed changes.
This information is accessible in README.md

Map icons:

- ---Player icons---

- ᐃ moving north
- ᐁ moving south
- ᐅ moving west
- ᐊ moving west

- ---Map icons---

- \` \` Empty space
- \` \`
- \## Planet
- @@ Spaceport
- §§ Sun
- :: Planetary rings

Take these packages and head north of here to the small planet by the sun, Vesta.
When you arrive at the spaceport ensure you are moving as slow as you can (speed 1).
GLHF! (I am so sorry that you had to read this wall of text)

## Spoilers

Final boss coordinates are: !* )!
This is encoded. look at your keyboard to figure it out.