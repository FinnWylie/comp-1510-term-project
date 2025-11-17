"""
Handles the movement functions from game.py
"""
import random


# TODO - check if this function needs doctests or unit tests
def move_character(character, board, speed):
    for each_space_moved in range(1, speed + 1):
        if character['direction'] == 'north':
            character["location"][1] -= speed
        elif character['direction'] == 'south':
            character["location"][1] += speed
        elif character['direction'] == 'east':
            character["location"][0] += speed
        else:
            character["location"][0] -= speed
        check_for_crash = check_player_location(character, board, speed)
        if not check_for_crash[1]:
            continue
        else:
            crash_ship(check_for_crash)


# TODO - check if this function needs doctests or unit tests
def crash_ship(crash_information):  # crash information in format (location, True)
    if crash_information[0] == 'rings':
        if random.randint(1, 3) == 3:
            print("You know flying through the rings at speed is dangerous, but you do it anyway. As the chunks of "
                  "rock streak by the cockpit windows, you realize that your skill isn't the only thing that matters "
                  "anymore, you're gonna need some luck. Actually probably a lot of luck.\n\n"
                  "Your hands slip on the controls, slick with sweat. You get the urge to wipe them on your pants, but "
                  "you know that that will definitely kill you. Focus. Focus. You have to focus. You can make it "
                  "through. Suddenly the gray streaks around you disappear, replaced by the deep blue water and bright "
                  "white clouds of the ocean planet Sors. You realize that you somehow made it through completely "
                  "unharmed. After that many close calls, you decide that you are never doing that again. Well at "
                  "least not at that high of a speed, maybe if you put your throttle as low as it could go... No. "
                  "You can't think about that, you're not ready to risk dying again - yet.")
            return 'rings_safe'
        else:
            print("You know flying through the rings at speed is dangerous, but you do it anyway. As the chunks of "
                  "rock streak by the cockpit windows, you realize that your skill isn't the only thing that matters "
                  "anymore, you're gonna need some luck. Actually probably a lot of luck.\n\n"
                  "Your thoughts end there, stopped by an asteroid. No one will bother to salvage your ship as it's "
                  "too destroyed to be worth anything to them. That means your body will be left here too, floating "
                  "disfigured, in the cold expanse - forever.")
            return 'rings'
    elif crash_information[0] == 'spaceport':
        print("Your spacecraft smashes into the spaceport, destroyed on impact. The spaceport is badly damaged, and "
              "several thousand people are injured. Your name won't be remembered, but your recklessness sure will be.")
        return 'spaceport'
    elif crash_information[0] == 'planet':
        print("You gape in wonder at the planet growing in front of you, soon you can't even see the blackness of "
              "space on the peripherals of your vision. Turning your ship away, you fire your thrusters, before you "
              "get too close. After a few minutes, a purple light starts flashing and an alarm goes off. You quickly "
              "bring up the rear camera's view on a screen. As you watch, a slight orange glow beings to blossom on "
              "the ends of your ship, not blue like the engine, but the pale colour of re-entry flames. As the blaring "
              "gravity alarm begins to fade into the background, your realize that the planet in the screen has been "
              "growing in size, ever so slightly. After several more minutes of trying anything you can think of, "
              "you turn your ship back around to face the planet. If you're going to die on re-entry, at least you'll "
              "give yourself a nice view.")
        return 'planet'
    else:  # sun
        print("This is the first time you've flow this ship using only it's cameras. A bright pale orange light leaks "
              "through the cracks of the heavy, metal, sun-shade panels covering the windows. One of the camera feeds "
              "freezes for just long enough for you to notice. It's not the first time that its happened, but it has "
              "become more frequent, that and the visual artifacting has become more noticeable. You begin to think of "
              "the reasons that might be causing it. As you come to the realization that it is because of the solar "
              "wind, the high speed, charged particles coming from the sun, your screens cut off completely. "
              "Normally that would be bad, but right now it's not bad. It's much worse. With the sun-shade down, you "
              "can't see out of your ship at all. You think for a second about putting it up, but you know that being "
              "this close to the sun with no sun-shade means that it's light would completely blind you, no matter the "
              "direction your face. Turning your ship to where you hope the sun isn't, you crank your throttle, "
              "knowing your only hope of surviving is getting out of here. An hour passes, then two, four, close to "
              "six now. The pinpricks of pale orange light, unchanged in brightness, continue to stream through "
              "paneling protecting the windows. Wondering what it would look like if that was your only source of "
              "light, you flick off the overhead and auxiliary lights. As your vision adjusts to the darkness, you "
              "realize that the sun shade is also starting to take on a dim, deep, orange glow. It seems that you "
              "pointed your ship in the wrong direction, all those hours ago. Desperately you turn your ship to a "
              "different direction, once again hoping that it is away from the sun. Around an hour and a half later, "
              "your ship's air conditioning gives up. As it slowly begins to get hotter, you think "
              "about just how much it had been helping your anxiety to not be directly feeling the sun's heat. The "
              "orange glow coming from the sun-shades, once only visible in complete darkness, has become bright "
              "enough to see with the lights on now. It's not long till it or another part of your ship gives out from "
              "the heat. You realize dryly, that you are quite literally \"going into the light\". Well, at least you "
              "and your spacecraft won't be floating around forever, lost as another piece of space junk.")
        return 'sun'


# TODO - check if this function needs doctests or unit tests
def check_player_location(character, board, speed):
    if speed == 1 and board[(character['location'])] == 'spaceport':
        return ('spaceport', False)
    elif speed == 1 and board[(character['location'])] == 'rings':
        return ('rings', False)
    else:
        if board[(character['location'])] == 'spaceport':
            return ('spaceport', True)
        elif board[(character['location'])] == 'planet':
            return ('planet', True)
        elif board[(character['location'])] == 'sun':
            return ('sun', True)
        elif board[(character['location'])] == 'rings':
            return ('rings', True)
        else:  # board empty
            return ('space', False)