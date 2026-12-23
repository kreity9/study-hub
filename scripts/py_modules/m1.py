# Module 1. Outputs and error messages are NOT typed here: make_py.py runs every program and fills them in.
GOALS = ["Show messages on the screen with print()", "Leave notes in your code that Python skips", "Save a value under a name, use it, and change it",
         "Tell text, whole numbers, decimals and True/False apart", "Join text and numbers in one sentence"]

LESSON = [
 dict(id="print", heading="Making Python say something",
  idea="Python reads your instructions from top to bottom, one line at a time. The instruction print() tells it to show something on the screen. Whatever you put inside the brackets is what shows up.",
  picture="It's like the message board at a ski lift. You decide what goes on the board, and everyone sees it.",
  examples=[
   dict(say="One line, one message.", code='print("Hello, Davon!")'),
   dict(say="Three lines. They show up in the same order you wrote them.", code='print("Lift opens at 9")\nprint("Wear a helmet")\nprint("Have fun")'),
   dict(say="Numbers work too. Python does the math first, then shows the answer.", code='print(7)\nprint(7 + 3)\nprint(20 - 5)', after="No quotes around numbers. Quotes are only for words."),
   dict(say="A comma lets you show two things on one line. Python adds the space for you.", code='print("Snow today:", 6)\nprint("Runs open:", 14, "of 20")')],
  mistake=dict(say="Forgetting the closing bracket or a quote. They always come in pairs: one opens, one closes.", code='print("Lift opens at 9"', fix='print("Lift opens at 9")'),
  turn=dict(task="Print two lines. The first line says Good morning. The second line shows the answer to 12 + 30, and Python has to do the math.",
   starter='# line 1: print Good morning\n\n# line 2: print 12 + 30\n',
   tests='''L=__out__.strip().split("\\n")
assert L!=[""], "Nothing printed yet. Start with print( and end with )."
assert L[0].strip().lower().rstrip(".!")=="good morning", "The first line should say Good morning, but it says: "+L[0]
assert len(L)>=2, "The first line is right. Now add a second print for 12 + 30."
assert L[1].strip()=="42", "The second line should be 42. Write print(12 + 30) with no quotes. Yours shows: "+L[1]
assert "+" in "".join(x.split("#")[0] for x in __src__.splitlines()), "You typed the answer yourself. Let Python do it: 12 + 30."
print("PASS")''',
   hint='Words need quotes: print("Good morning"). Math has no quotes.', answer='print("Good morning")\nprint(12 + 30)')),

 dict(id="strings", heading="Text is called a string",
  idea="Any text inside quotes is called a string. The quotes tell Python: this is text, don't try to understand it, just keep it exactly like this. The quotes themselves never show on the screen.",
  picture="Quotes are like the wrapper on a sandwich. The wrapper shows where the sandwich starts and stops, but you don't eat it.",
  examples=[
   dict(say="Double quotes and single quotes do the same job. Pick one and stick with it.", code="print(\"hot cocoa\")\nprint('hot cocoa')"),
   dict(say="A number inside quotes is text, not a number. Look at the difference.", code='print(5 + 5)\nprint("5 + 5")', after="The first line does math. The second line just shows what is between the quotes."),
   dict(say="Text that has an apostrophe goes in double quotes, so Python doesn't stop early.", code='print("It\'s snowing")'),
   dict(say="A plus sign glues two strings together. It doesn't add a space, so you add one yourself.", code='print("snow" + "board")\nprint("snow" + " " + "day")')],
  mistake=dict(say="Leaving the quotes off. Without quotes, Python thinks the word is a name it should already know.", code='print(cocoa)', fix='print("cocoa")'),
  turn=dict(task="Glue strings together with + so the screen shows exactly: winter break",
   starter='print("winter" + "break")\n',
   tests='''o=__out__.strip()
assert o!="winterbreak", "Almost. There is no space yet. Put a space inside quotes between the two words."
assert o=="winter break", "It should show: winter break. Yours shows: "+o
assert "+" in "".join(x.split("#")[0] for x in __src__.splitlines()), "It looks right. Now do it with + to practice gluing."
print("PASS")''',
   hint='A space is text too: " "', answer='print("winter" + " " + "break")')),

 dict(id="comments", heading="Notes to yourself",
  idea="A line that starts with # is a comment. Python skips it completely. You write comments for people: the future you, a teacher, or anyone reading your code.",
  picture="It's a sticky note on a recipe. The oven doesn't read it, but it helps the cook.",
  examples=[
   dict(say="The first line is a note. Only the second line runs.", code='# say hi to the skiers\nprint("Hi, skiers!")'),
   dict(say="A comment can sit at the end of a line. Python stops reading at the #.", code='print("Closed at 4")  # change this in spring'),
   dict(say="Put # in front of a line to turn it off without deleting it. Try taking the # away.", code='print("Lift 1 is open")\n# print("Lift 2 is open")\nprint("Lift 3 is open")'),
   dict(say="Inside quotes, # is just a normal character. It is not a comment there.", code='print("You are skier #1")')],
  mistake=dict(say="Writing a note without the #. Python tries to run your sentence and gets confused.", code='this shows the price\nprint(75)', fix='# this shows the price\nprint(75)'),
  turn=dict(task="Turn off the second line with # so only Open and Bye show up. Then add your own note on the first line.",
   starter='\nprint("Open")\nprint("Secret")\nprint("Bye")\n',
   tests='''o=__out__.split()
assert "Secret" not in o, "Secret still shows up. Put a # at the very start of that line."
assert o==["Open","Bye"], "Only Open and Bye should show. Yours shows: "+" ".join(o)
c=[x for x in __src__.split("\\n") if x.strip().startswith("#")]
assert any("Secret" in x for x in c), "Do not delete the Secret line. Put a # in front of it."
assert any("Secret" not in x and len(x.strip())>2 for x in c), "Now add a note of your own at the top. Start it with #."
print("PASS")''',
   hint='A note looks like this: # my first note', answer='# my first note\nprint("Open")\n# print("Secret")\nprint("Bye")')),

 dict(id="variables", heading="Saving a value under a name",
  idea="A variable is a name you give to a value so you can use it later. Write the name, one equals sign, then the value. After that, Python swaps the name for the value every time it sees it.",
  picture="It's a box with a name tag. You put something in once, and then you just say the name on the tag.",
  fig=dict(boxes=[dict(name="snow_inches", value="8", note="a number"), dict(name="message", value='"Snow day!"', note="some text")], caption="The name goes on the tag. The value goes in the box."),
  examples=[
   dict(say="Make it on line 1, use it on line 2.", code='snow_inches = 8\nprint(snow_inches)'),
   dict(say="Text goes in a box too. Remember its quotes.", code='message = "Snow day!"\nprint(message)'),
   dict(say="Save it once, use it many times. Change Maya to your name and run it.", code='name = "Maya"\nprint("Welcome,", name)\nprint("Your locker is ready,", name)', after="You changed one line and both messages changed. That is why variables are useful."),
   dict(say="You can do math with the names.", code='ticket = 75\nlunch = 15\nprint(ticket + lunch)')],
  mistake=dict(say="Putting quotes around the name. Then Python shows the name itself, not what's in the box. This one gives no error, so it's sneaky.", code='price = 75\nprint("price")', fix='price = 75\nprint(price)'),
  turn=dict(task="Make a variable called drink and save the text hot cocoa in it. Then print the variable.",
   starter='# make the variable\n\n# print it\n',
   tests='''assert "drink" in globals(), "There is no variable called drink yet. Start with: drink ="
assert isinstance(drink,str), "drink should be text, so it needs quotes."
assert drink.strip().lower()=="hot cocoa", "drink should hold hot cocoa. Right now it holds: "+repr(drink)
assert __out__.strip()!="drink", "You printed the word drink. Take the quotes off to print what is in the box."
assert drink in __out__, "The variable is right. Now print it: print(drink)"
print("PASS")''',
   hint='Name on the left, value on the right: drink = "..."', answer='drink = "hot cocoa"\nprint(drink)')),

 dict(id="changing", heading="Changing what's in the box",
  idea="You can put a new value in a variable any time. The old value is gone, and Python uses the newest one. You can also use the old value to make the new one.",
  picture="Think of the score in a game. The word score stays the same all game, but the number in it keeps changing.",
  fig=dict(boxes=[dict(name="snow_inches", value="8", note="line 1"), dict(name="snow_inches", value="12", note="line 2")], arrow="+ 4", caption="Same box, new value. Python works out the right side first, then puts the answer in the box."),
  examples=[
   dict(say="The second line replaces the first one.", code='lift = "closed"\nlift = "open"\nprint(lift)'),
   dict(say="Add to what's already there. Read line 2 as: the new snow_inches is the old snow_inches plus 4.", code='snow_inches = 8\nsnow_inches = snow_inches + 4\nprint(snow_inches)'),
   dict(say="Print before and after, so you can watch it change.", code='score = 10\nprint("Before:", score)\nscore = score + 5\nprint("After:", score)'),
   dict(say="+= is the short way to write the same thing. You'll see it a lot.", code='coins = 3\ncoins += 2\nprint(coins)', after="coins += 2 means coins = coins + 2.")],
  mistake=dict(say="Doing the math but not saving it. Line 2 works out 15 and then throws it away. No error, just the wrong answer.", code='score = 10\nscore + 5\nprint(score)', fix='score = 10\nscore = score + 5\nprint(score)'),
  turn=dict(task="You have 20 dollars. You buy a cocoa for 6. Change money by using its old value, then print it.",
   starter='money = 20\n# take away 6 here\n\nprint(money)\n',
   tests='''assert "money" in globals(), "Keep the variable called money."
assert money!=20, "money is still 20. Did you save the answer? Start the line with money ="
assert money==14, "It should end at 14, but money is "+str(money)
assert "money - 6" in " ".join(__src__.split()) or "money -= 6" in " ".join(__src__.split()) or "money-6" in __src__ or "money-=6" in __src__, "The answer is right, but let Python do the math: money - 6"
print("PASS")''',
   hint='The new money is the old money minus 6. Write that with money on both sides.', answer='money = 20\nmoney = money - 6\n\nprint(money)')),

 dict(id="types", heading="The four kinds of values",
  idea="Every value has a type, which means what kind of thing it is. There are four basic ones. str is text. int is a whole number. float is a number with a decimal point. bool is True or False. Ask Python with type().",
  picture="A lift ticket has all four: your name (str), your age (int), the price 74.50 (float), and whether you rented skis (bool).",
  fig=dict(boxes=[dict(name="name", value='"Maya"', note="str: text"), dict(name="age", value="19", note="int: whole number"), dict(name="price", value="74.5", note="float: decimal"), dict(name="rented", value="True", note="bool: yes or no")]),
  examples=[
   dict(say="type() tells you what kind a value is. Look for the word between the quotes.", code='print(type("Maya"))\nprint(type(19))\nprint(type(74.5))\nprint(type(True))'),
   dict(say="It works on variables too.", code='age = 19\nprint(type(age))'),
   dict(say="Quotes change everything. One of these is a number and one is text.", code='print(type(5))\nprint(type("5"))'),
   dict(say="That matters for +. Numbers add. Text sticks together.", code='print(5 + 5)\nprint("5" + "5")', after="If your math ever gives you 55, one of your numbers is probably text."),
   dict(say="A decimal point makes it a float, even when the number is whole.", code='print(type(4))\nprint(type(4.0))\nprint(10 / 2)', after="Dividing with / always gives a float.")],
  mistake=dict(say="Writing true or false in small letters, or in quotes. A bool is True or False: capital letter, no quotes.", code='is_open = true', fix='is_open = True\nprint(is_open)'),
  turn=dict(task="Make four variables, one of each type: city (text), people (a whole number), temp (a decimal number), snowing (True or False).",
   starter='city = \npeople = \ntemp = \nsnowing = \n\nprint(type(city), type(people), type(temp), type(snowing))\n',
   tests='''assert type(city) is str, "city should be text. Put quotes around it."
assert type(people) is int, "people should be a whole number with no quotes and no decimal point."
assert type(temp) is float, "temp needs a decimal point, like 28.5."
assert type(snowing) is bool, "snowing should be True or False, with a capital letter and no quotes."
print("PASS")''',
   hint='city = "Tracy" is text. temp = 28.5 is a float.', answer='city = "Tracy"\npeople = 98000\ntemp = 28.5\nsnowing = False\n\nprint(type(city), type(people), type(temp), type(snowing))')),

 dict(id="names", heading="Good names for your boxes",
  idea="A variable name can have letters, numbers and underscores. It can't have spaces or dashes, and it can't start with a number. Big and small letters count, so Snow and snow are two different names.",
  picture="It's like a username. Some characters aren't allowed, and one wrong letter means a different person.",
  examples=[
   dict(say="Use small letters and put _ where a space would go.", code='ski_lift_price = 75\nprint(ski_lift_price)'),
   dict(say="A number is fine anywhere except the front.", code='run1 = "Easy Street"\nrun2 = "Black Bear"\nprint(run1, "then", run2)'),
   dict(say="Capital letters make a different name. These are two boxes.", code='snow = 4\nSnow = 9\nprint(snow)\nprint(Snow)'),
   dict(say="A clear name explains itself. Both programs work, but which one would you rather read?", code='x = 3\ny = 75\nprint(x * y)\n\npeople = 3\nticket_price = 75\nprint(people * ticket_price)')],
  mistake=dict(say="Spelling the name a different way the second time. This is the most common error you'll see. Read the last line of the error: it tells you which name it doesn't know.", code='ski_lift_price = 75\nprint(ski_lift_prise)', fix='ski_lift_price = 75\nprint(ski_lift_price)'),
  turn=dict(task="These two names break the rules. Fix both names so the program runs and prints 12.",
   starter='snow depth = 12\n2day = snow depth\nprint(2day)\n',
   tests='''assert __out__.strip()=="12", "It should print 12. Yours prints: "+__out__.strip()
n=[k for k in list(globals()) if not k.startswith("__") and globals()[k]==12]
assert len(n)>=2, "Keep both variables: one for the depth and one for today."
print("PASS")''',
   hint='Swap the space for _ and move the 2 away from the front.', answer='snow_depth = 12\ntoday = snow_depth\nprint(today)')),

 dict(id="joining", heading="Putting text and numbers in one sentence",
  idea="You can glue text to text with +. You can't glue text to a number. str() turns a number into text, and then + works.",
  picture="Two puzzle pieces only click if their edges match. str() changes the edge of the number piece so it fits.",
  examples=[
   dict(say="str() turns 75 into \"75\", so it can be glued.", code='price = 75\nprint("Ticket: $" + str(price))'),
   dict(say="Build a longer sentence. Watch the spaces inside the quotes.", code='name = "Frosty"\nheight = 48\nprint(name + " is " + str(height) + " inches tall.")'),
   dict(say="Save the finished sentence in a variable, then print it.", code='runs = 6\nreport = "I skied " + str(runs) + " runs today."\nprint(report)'),
   dict(say="It goes the other way too. int() turns text into a whole number.", code='typed = "12"\nprint(int(typed) + 3)', after="You will need this in Module 2, because everything a person types arrives as text."),
   dict(say="A comma in print() doesn't need str(). Handy for a quick look, but it doesn't make one string you can save.", code='runs = 6\nprint("Runs:", runs)')],
  mistake=dict(say="Gluing text to a number. Python won't guess what you meant, so it stops.", code='height = 48\nprint("Height: " + height)', fix='height = 48\nprint("Height: " + str(height))'),
  turn=dict(task="Use the two variables to make the sentence: Rook has 3 coins",
   starter='player = "Rook"\ncoins = 3\n\n# build the sentence with + and str()\nsentence = \n\nprint(sentence)\n',
   tests='''assert isinstance(sentence,str), "sentence should be text."
want=player+" has "+str(coins)+" coins"
assert sentence.strip().rstrip(".")==want, "It should say: "+want+". Yours says: "+sentence
assert "str(" in "".join(x.split("#")[0] for x in __src__.splitlines()), "Use the variable coins with str(coins) instead of typing 3."
print("PASS")''',
   hint='player + " has " + ... and then the number inside str( )', answer='player = "Rook"\ncoins = 3\n\nsentence = player + " has " + str(coins) + " coins"\n\nprint(sentence)')),
]

QUIZ = [
 dict(q="What does print() do?", options=["Sends a page to your printer", "Shows something on the screen", "Saves a value under a name", "Leaves a note Python will skip"], answer=1, why="print() shows whatever is inside the brackets on the screen."),
 dict(q="What does this print?", code='x = 5\ny = x + 2\nprint(y)', options=["5", "x + 2", "7", "y"], answer=2, why="x is 5, so x + 2 is 7. That goes in y, and print(y) shows what's in y."),
 dict(q="What does this print?", code='print("snow" + "man")', options=["snowman", "snow man", "snow + man", "Error"], answer=0, why="+ glues two strings together and adds no space."),
 dict(q="Which name is allowed for a variable?", options=["2snow", "snow-depth", "snow depth", "snow_depth"], answer=3, why="No number at the front, no dashes and no spaces. An underscore is fine."),
 dict(q="What does this print?", code='print("5" + "5")', options=["10", "55", "5 + 5", "Error"], answer=1, why="The quotes make both of them text, and + glues text together."),
 dict(q="What does this print?", code='score = 10\nscore = score + 5\nscore = score + 5\nprint(score)', options=["10", "15", "20", "Error"], answer=2, why="10 becomes 15, and then 15 becomes 20. Python always uses the newest value."),
 dict(q="What does this print?", code='print("Go")\n# print("Stop")\nprint("Slow")', options=["Go, Slow", "Go, Stop, Slow", "Stop", "Go, # print(\"Stop\"), Slow"], answer=0, why="The line that starts with # is a comment, so Python skips it."),
 dict(q="What type is 28.5?", options=["str", "int", "bool", "float"], answer=3, why="It's a number with a decimal point, and that is a float."),
 dict(q="This program stops with an error. Why?", code='age = 19\nprint("Age: " + age)', options=["You can't use age as a name here", "You can't glue text to a number", "You can't show numbers with print()", "You can't have a space in quotes"], answer=1, why="\"Age: \" is text and age is a number. str(age) turns the number into text so + works.", breaks=True),
 dict(q="What does this print?", code='price = 75\nprint("price")', options=["75", "Error", "price", "\"price\""], answer=2, why="The quotes make it the word price. Take the quotes off to see what's in the box."),
]

EXERCISE = dict(title="Build a snowman profile", instructions="Make five variables that describe a snowman, then print a sentence about it.",
 intro="Make five variables that describe a snowman, then print a sentence about it. You've used every piece of this in the lesson.",
 steps=["snowman_name is text, like \"Frosty\".", "height_inches is a whole number bigger than 0.", "temperature_f is a decimal number, like 28.5.", "is_melting is True or False.", "description is a sentence made with + and str(). It should read like: Frosty is 48 inches tall."])

ACT = dict(
 predict=dict(title="What will it print?", intro="Be the computer. Read each program from the top and type exactly what shows on the screen.", items=[
  dict(code='print("Snow")\nprint("Day")', hint="Two prints make two lines.", why="Each print() starts a new line."),
  dict(code='a = 4\nb = a\na = 9\nprint(b)', hint="When line 2 runs, what is in a?", why="b got the value a had at that moment, which was 4. Changing a later doesn't change b."),
  dict(code='print("3" + "4")\nprint(3 + 4)', hint="One line has text, the other has numbers.", why="Text sticks together and makes 34. Numbers add and make 7."),
  dict(code='coins = 10\n# coins = 50\ncoins = coins - 3\nprint(coins)', hint="Python skips the line with #.", why="The middle line is a comment, so coins goes from 10 to 7."),
  dict(code='pet = "cat"\nprint("pet")\nprint(pet)', hint="Quotes mean text. No quotes means look in the box.", why="With quotes you get the word pet. Without quotes you get what's in the box.")]),
 fix=dict(title="Fix the bug", intro="Each program is broken in one place. Run it, read what Python says, and repair it.", items=[
  dict(goal="This should print: Good luck, Vex", code='player = "Vex"\nprint("Good luck, " + Player)', tests='assert __out__.strip()=="Good luck, Vex", "It should print: Good luck, Vex"\nprint("PASS")', hint="Compare the name on line 1 and line 2, letter by letter.", solution='player = "Vex"\nprint("Good luck, " + player)', why="Player and player are two different names to Python."),
  dict(goal="This should print: Level 7", code='level = 7\nprint("Level " + level)', tests='assert __out__.strip()=="Level 7", "It should print: Level 7"\nassert "level" in __src__.split("print",1)[1], "Use the variable level, not a typed 7."\nprint("PASS")', hint="You can't glue text to a number. Which command turns a number into text?", solution='level = 7\nprint("Level " + str(level))', why="str(level) turns 7 into text, so + can glue it."),
  dict(goal="Lunch costs 15, so this should print: 25", code='money = 40\nmoney - 15\nprint(money)', tests='assert __out__.strip()=="25", "It should print 25. Yours prints: "+__out__.strip()\nassert "15" in __src__, "Let Python take the 15 away."\nprint("PASS")', hint="Line 2 does the math but doesn't save it anywhere.", solution='money = 40\nmoney = money - 15\nprint(money)', why="money = money - 15 puts the answer back in the box."),
  dict(goal="This should print: It's a powder day", code="print('It's a powder day')", tests='assert __out__.strip()=="It\'s a powder day", "It should print: It\'s a powder day"\nprint("PASS")', hint="The apostrophe ends the text too early. What other kind of quotes can you use?", solution='print("It\'s a powder day")', why="Inside double quotes, an apostrophe is just a letter.")]))

MINUTES = 60
PICTURE = dict(src="img/pic/py-1.webp", alt="A wooden message board on two posts in the snow, with a small roof, blank paper notes pinned to it and a lantern on the side",
  text="A program is a list of instructions. The first one you learn puts a message on the screen, like a note on this board.")

STORY = dict(title="The sign at the beginner hill",
 setup=["Mateo teaches people who have never been on skis. Next to the small hill stands a big electric sign, and a few lines of Python decide what it says.",
        "The person who wrote those lines has moved away. This morning the sign still shows last week's numbers, and new skiers keep walking to the wrong side of the hill.",
        "Mateo knows you've started to learn Python. The first lesson begins in half an hour."],
 needs="What the sign needs",
 picture=dict(src="img/pic/py-1-story.webp", alt="A gentle snowy beginner hill with small colored flags, a row of short skis standing in the snow, and a big dark sign on two posts with no text"),
 steps=[
  dict(happened="The number of learners shows up in three places: at the top, next to the clock and at the bottom. Somebody has changed only two of them, so the sign says 9 and also 6.",
   see=["The number is different every day", "All three places should always agree"], need="Change the number once, and all three places follow.",
   ask="How should the program keep the number?",
   options=[dict(t="Type it into all of the three print lines by hand", why="That's how it went wrong. Three places to change means that one day you'll forget one."),
            dict(t="Save it in a variable and print that three times", why="You change one line, and every place that uses the name shows the new number."),
            dict(t="Write it in a comment right above the three lines", why="Python skips comments. The three lines would never find out about the new number.")],
   answer=1),
  dict(happened="It works, and learners is 9. Then two more people come running with their boots still open. Mateo wants the program to work out the new number.",
   see=["learners holds 9", "The next line of the program is print(learners)"], need="The sign should say 11.",
   ask="Which line goes in between?", codeopts=True,
   options=[dict(t="learners + 2", why="Python works out 11 and then throws it away. The box still holds 9, so the sign says 9."),
            dict(t="learners = +2", why="This puts a plain 2 in the box. The 9 people from before are gone."),
            dict(t="learners += 2", why="It takes the old number, adds 2 and saves it under the same name. Now the box holds 11.")],
   answer=2, check=dict(code='learners = 9\n@@\nprint(learners)', tests='assert __out__=="11"\nprint("PASS")')),
  dict(happened="Skis cost extra today, 5 dollars on top of the normal price. You add the 5, and the program stops with a TypeError.",
   see=["The error is on line 2", "Line 1 ran without any trouble"], need="Find out why Python can't add the 5.",
   code='price = "39.50"\nprint(price + 5)', breaks=True,
   ask="What's wrong?",
   options=[dict(t="The price has quotes around it, so it's text", why="Right. Text and a number don't go together with +. Take the quotes off, and 39.50 is a float."),
            dict(t="The price has a decimal point, and 5 doesn't", why="That's no problem. Python can add a float and an int, so 39.50 + 5 works fine without the quotes."),
            dict(t="The price must be saved again before adding", why="You can use a variable in math as often as you like. Saving is only needed if it should change.")],
   answer=0),
  dict(happened="The sign also says that the rope tow is closed. It's running today, but tomorrow it will be closed again. Mateo doesn't want to type that line a second time.",
   see=["The line is print(\"Rope tow is closed\")", "The lines above and below it should stay"], need="Not on the sign today, but still in the code for tomorrow.",
   ask="What do you turn the line into?", codeopts=True,
   options=[dict(t='# print("Rope tow is closed")', why="Python skips the whole line now. Tomorrow Mateo takes the # away, and the line is back."),
            dict(t='print("# Rope tow is closed")', why="Between quotes, # is a normal character. The message would show up with a # in front."),
            dict(t='print(# "Rope tow is closed")', why="Python stops reading at the #. The closing bracket is gone too, so you get an error.")],
   answer=0, check=dict(code='print("Welcome")\n@@\nprint("Ski slowly")', tests='assert __out__=="Welcome\\nSki slowly"\nassert "closed" in __src__\nprint("PASS")')),
  dict(happened="Last one. The sign should tell people where to go. The gate changes every day, so its number is in a variable. Your first try said: Meet at gate3at 2",
   see=["gate holds the number 3", "There are no spaces around the 3"], need="The sign should say: Meet at gate 3 at 2",
   ask="What goes inside print()?", codeopts=True,
   options=[dict(t='"Meet at gate" + " str(gate) " + "at 2"', why="With quotes around it, str(gate) is only text. The sign would show those letters, and not the 3."),
            dict(t='"Meet at gate " + str(gate) + " at 2"', why="str() turns the 3 into text, and the two spaces inside the quotes keep the words apart."),
            dict(t='"Meet at gate" + " " + gate + " at 2"', why="The spaces are right. But gate is a number, and you can't glue a number to text.")],
   answer=1, check=dict(code='gate = 3\nprint(@@)', tests='assert __out__=="Meet at gate 3 at 2"\nprint("PASS")')),
 ],
 end="At nine o'clock, eleven people stand at gate 3 and not one is on the wrong side. Mateo looks up at the sign, then at you, and asks if you're free tomorrow.")
