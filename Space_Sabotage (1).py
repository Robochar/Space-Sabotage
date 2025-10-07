import random
import time

north = 3
east = 4

walln = 0
walle = 0
walls = 0
wallw = 0

key = 0
shields = 0

timer = 300

room = 0

win = 0

def lose():
    print ("Unfortunatley you were unable to make it off the UIF Nipper in one piece. Do not despair however, for this is merely a game and you can try again if you so desire! Better luck next time!")
    time.sleep(10)
    global north
    global east
    global walln
    global walle
    global walls
    global wallw
    global key
    global shields
    global timer
    north = 3
    east = 4
    walln = 0
    walle = 0
    walls = 0
    wallw = 0
    key = 0
    shields = 0
    timer = 300
    start()

def move():
    global north
    global east
    global timer
    dire = input ("Which way do you want to go(N,S,E,W)?")
    if dire == ("N"):
        north = north + 1
    elif dire == ("S"):
        north = north - 1
    elif dire == ("E"):
        east = east + 1
    elif dire == ("W"):
        east = east - 1
    else:
        print ("Invalid direction, you are pushing against a wall and wasting time.")
        move()
    timer = timer - 10
    if timer == 0:
        print ("You sprint desperatly about the ship looking for a way off, but alas, as the timer reaches 0 the reactor goes critical and you are dead too soon to appreciate the impressive display that you make in the night sky....")
        lose()

def start():
    print ("You awaken suddenly to a series of alarms. Glancing around you can see none of your fellow crewmates, perhaps they are dealing with a situation. Then you realise the purpose of the alarm, it signals the ships self destruct has been triggered. For now your best move would be to find a shuttlecraft and evacuate, plenty of time for question later!")
    time.sleep(5)
    print ('You are in one of the bunk rooms of your ship, the frigate "UIF Nipper". These ships are very simply designed for interchangability, simplicity, and mass production, so the accessible sections form a simple 6x6 selection of rooms and stations, with doors connecting on all sides where possible. This particularl room is of little interest or significance to your current sitation.')
    time.sleep(5)
    print ("The number 300 suddenly appears on every monitor in view and begins counting down, looks like you have 5 minutes to get the hell out of here!")
    time.sleep(2)


def hangar():
    global win
    print ("You are in one of the hangar bays. Interestingly none of the shuttlecraft appear to be missing, perhaps the crew all escaped via the other bay?")
    rnd = input ("Would you like to attempt to escape on one of the shuttlecraft? (Y/N)")
    if key == 0 and rnd == ("Y"):
        print ("To use any of these craft you will need an access key, better scour the ship for one quick! Some of the crew have been known to leave them lying around the southern end of the ship sometimes")
    if key == 1 and rnd == ("Y") and shields == 0:
        print ("Hooray, you have the key and are now powering up your means of escape. Hurriedly you acclerate out of the hanagar bay, too late remembering you have not lowered the bay shields. As the explosion of your small craft makes your death only slightly premature, an entity you never got to know gloats privately from behind their view screen a safe distance away in space.")
        lose()
    if key == 1 and rnd == ("Y") and shields == 1:
        print ("Hooray, you have the key and are now powering up your means of escape! Having remembered to lower the shields you soar out of your ship, your elation cut short as witness a mighty explosion mark it's self destruct timer reaching 0. A moment later you come to a jarring halt and your shuttle begins being pulled in the opposite direction as some alien craft you do not recognise emerges from it's cloacking technology. Perhaps you will soon have answers to some of the questions you may have as to what has just occured, if you survive what is to come......")
        print ("Congratulations on Winning Star Sabotage! If you enjoyed this game feel free to tell John he is really fucking great and possibly shower him in gifts, then maybe he will make more. Maybe....")
        win = 1
        time.sleep(10)
        start()
    

def keys():
    global key
    print ("You don't recall what function exactly the terminals in this room serve, but are confident they are not relavant to your current predicament. What is relevant however is the shuttle keycard you spot left behind on someones seat. Hurriedly your grab it and continue on your way.")
    key = 1

def bunk():
    print ("You seem to be back in the crew bunks, where you started. No time to nap now, get going!")

def location():
    room = random.randint(1,6)
    global timer
    if room == 1:
        print ("The various terminals in the room serve mundane functions, irrelevant to the immediate crisis. They do however tell you you have " + str(timer) + " seconds remaining till detonation")
    if room == 2:
        print ("Some sort of stasis leak appears to be affecting this room. Fortunatly it not only appears unharmful, but you seem to travel through this room instantly, losing no time in doing so!")
        timer = timer + 10
    if room == 3:
        print ("Some sort of stasis leak appears to be affecting this room. Unfortunatley, while not directly harmful, time here is moving more slowly than throughout the rest of the ship, best not to linger here!")
        timer = timer - 10
    if room == 4:
        print ("you are in a transporter room. While this might ordinarily make an effective escape strategy, you have no idea how to operate the device.")
        rnd = input ("Would you like to attempt to use the transporter on yourself?(Y/N)")
        if rnd == ("Y"):
            print ("The transporter room fades from view, only for another section of the ship to appear in front of you, the transporter must have been set to short range. Still, lucky you didn't materialise in the vaccum of space eh!")
            north = random.randint(0,6)
            east = random.randint(0,6)
    if room == 5:
        print ("The various terminals in the room serve mundane functions, irrelevant to the immediate crisis. They do however tell you you have " + str(timer) + " seconds remaining till detonation")
    if room == 6:
        print ("The various terminals in the room serve mundane functions, irrelevant to the immediate crisis. They do however tell you you have " + str(timer) + " seconds remaining till detonation")

def non():
    print ("The wall of the ship blocks your passage further north")
    walln = 1
def nos():
    print ("The wall of the ship blocks your passage further south")
    walls = 1
def noe():
    print ("The wall of the ship blocks your passage further east")
    walle = 1
def now():
    print ("The wall of the ship blocks your passage further west")
    wallw = 1

start()


while timer >= 1:
    if north >= 7:
        north = 6
        print ("That's a wall you fool.")
        move()
    if north < 1:
        north = 1
        print ("That's a wall you fool.")
        move()
    if east >= 7:
        east = 6
        print ("That's a wall you fool.")
        move()
    if east < 1:
        east = 1
        print ("That's a wall you fool.")
        move()
    if north == 6:
        non()
    if north == 1:
        nos()
    if east == 6:
        noe()
    if east == 1:
        now()
    if north != 6:
        walln = 1
    if north != 1:
        walls = 1
    if east != 6:
        walle = 1
    if east != 1:
        wallw = 1
    if north == 6 and east == 4:
        print ("At last, you've found the shield station! Shields are great, but right now they are blocking any craft you might find from escaping. You lower them immediatly with no concern for the potential dangers you may be exposed to.")
        shields = 1
    elif north == 4 and east == 1:
        hangar()
    elif north == 4 and east == 6:
        hangar()
    elif north == 2 and east == 2:
        keys()
    elif north == 1 and east == 6:
        keys()
    elif north == 3 and east == 4:
        bunk()
    else:
        location()
    move()
    
