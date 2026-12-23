# Module 3. Outputs and error messages are NOT typed here: make_py.py runs every program and fills them in.
MINUTES = 60
GOALS = ["Do math with + - * / ** and tidy a long answer with round()", "Find full groups and leftovers with // and %", "Compare values with ==, !=, <, >, <= and >=",
         "Make decisions with if, elif and else", "Join questions with and, or and not"]
PICTURE = dict(src="img/pic/py-3.webp", alt="A ski trail that splits in two at a wooden signpost, one path into the pines and one down an open slope",
  text="A trail split works like this module. You look at the facts, answer yes or no, and take one path.")

LESSON = [
 dict(id="math", heading="Python as a calculator",
  words=[["+  -  *  /", "Add, subtract, multiply, divide"], ["**", "Power: 2 ** 3 means 2 times 2 times 2"], ["round(x, 2)", "Rounds x to 2 digits after the point"]],
  idea="Python does math right in your code. The star * multiplies and the slash / divides. Two stars ** make a power. One thing to remember: the slash always gives a decimal number, even when the answer is whole. So 8 / 2 is 4.0, not 4. When an answer has too many digits, round() shortens it.",
  picture="Think of a kitchen scale that always shows one decimal. Two pounds of flour still reads 2.0.",
  examples=[
   dict(say="The four basics.", code='print(8 + 4)\nprint(8 - 4)\nprint(8 * 4)\nprint(8 / 4)', after="Only the last one has a point in it. That is the slash at work."),
   dict(say="A power. This is 2 times 2 times 2.", code='print(2 ** 3)\nprint(5 ** 2)'),
   dict(say="A long answer, and the same answer rounded to 2 digits.", code='print(10 / 3)\nprint(round(10 / 3, 2))'),
   dict(say="Math works with variables too, of course.", code='miles = 26\nhours = 4\nprint(miles / hours, "miles per hour")')],
  mistake=dict(say="Using x or ^ like on paper. In Python, ^ is a different tool that is not a power.", code='side = 6\nprint(side ^ 2)', fix='side = 6\nprint(side ** 2)', silent=True),
  turn=dict(task="A square ice rink is 30 feet on each side. Its area is the side to the power of 2. Print the area using side and **.",
   starter='side = 30\n# print the area: side to the power of 2\n',
   tests='''assert __out__.strip() != "", "Nothing printed yet. Put your math inside print( )."
assert __out__.strip() != "60", "60 is 30 times 2. A power of 2 means 30 times 30, and that needs two stars."
assert __out__.strip() == "900", "The area should be 900. It shows: " + __out__
assert "**" in "".join(x.split("#")[0] for x in __src__.splitlines()), "The number is right. Now get it with ** for practice."
print("PASS")''',
   hint="Two stars make a power: side ** 2", answer='side = 30\nprint(side ** 2)')),

 dict(id="order", heading="Which part goes first",
  words=[["( )", "Do this part first"]],
  idea="Python doesn't just read math from left to right. Powers go first, then times and divide, then plus and minus. That is the same order you learned in school. Parentheses beat everything, so put them around the part you want done first.",
  picture="It's like getting dressed for snow. Socks go before boots, whatever order they lie on the floor.",
  examples=[
   dict(say="Times goes first: 3 * 4 is 12, then add 2.", code='print(2 + 3 * 4)'),
   dict(say="Parentheses change that: 2 + 3 is 5, then times 4.", code='print((2 + 3) * 4)'),
   dict(say="An average. Add everything first, then divide.", code='mon = 4\ntue = 8\nprint((mon + tue) / 2)'),
   dict(say="A power goes before times.", code='print(3 * 2 ** 2)\nprint((3 * 2) ** 2)')],
  mistake=dict(say="Forgetting the parentheses in an average. Python divides only the last number.", code='print(4 + 8 / 2)', fix='print((4 + 8) / 2)', silent=True),
  turn=dict(task="A bus ride costs 2 dollars and a snack costs 3 dollars. You do both on 5 days. The answer should be 25, but the code says 17. Fix it.",
   starter='ride = 2\nsnack = 3\ndays = 5\nprint(ride + snack * days)\n',
   tests='''assert __out__.strip() != "17", "Still 17. Python does snack * days first. Put parentheses around the part that should go first."
assert __out__.strip() == "25", "It should print 25. It shows: " + __out__
assert "(ride + snack)" in __src__ or "(snack + ride)" in __src__, "The number is right. Now get it with parentheses around ride + snack."
print("PASS")''',
   hint="One day costs ride + snack. That sum has to happen before the times.", answer='ride = 2\nsnack = 3\ndays = 5\nprint((ride + snack) * days)')),

 dict(id="leftover", heading="Full groups and leftovers",
  words=[["//", "Divides and drops the part after the point"], ["%", "What is left over after dividing. Its name is modulo"]],
  idea="Sometimes you don't want a decimal. You want to know how many full groups there are, and how many are left over. Two slashes // give the full groups. The percent sign % gives the leftover, called the remainder. It has nothing to do with percent.",
  picture="Pack 17 snowballs into boxes of 5. You fill 3 boxes, and 2 snowballs stay in your hands.",
  fig=dict(boxes=[dict(name="17 // 5", value="3", note="full boxes"), dict(name="17 % 5", value="2", note="left over")], caption="Both answers come from the same division."),
  examples=[
   dict(say="17 snowballs, 5 in each box.", code='snowballs = 17\nprint(snowballs // 5)\nprint(snowballs % 5)'),
   dict(say="Compare it with the normal slash.", code='print(17 / 5)\nprint(17 // 5)'),
   dict(say="Is a number even? Then nothing is left over when you divide by 2.", code='print(8 % 2)\nprint(9 % 2)', after="0 means even. 1 means odd."),
   dict(say="When the total is smaller than one group, everything is left over.", code='print(3 // 5)\nprint(3 % 5)')],
  mistake=dict(say="Mixing the two up. This should say how many are left over, but // counts full boxes.", code='gloves = 23\nprint("Left over:", gloves // 10)', fix='gloves = 23\nprint("Left over:", gloves % 10)', silent=True),
  turn=dict(task="A film is 100 minutes long. Print the full hours on the first line, and the minutes left over on the second line. Use // and %.",
   starter='film = 100\n# line 1: full hours\n# line 2: minutes left over\n',
   tests='''L = __out__.split()
assert len(L) == 2, "Print two lines with one number each. Right now there are " + str(len(L)) + "."
assert L != ["40", "1"], "Both numbers are right, but they are in the wrong order. Hours come first."
assert L[0] == "1", "The first line should be 1 full hour. Use // 60. It shows: " + L[0]
assert L[1] == "40", "The second line should be 40 minutes left. Use % 60. It shows: " + L[1]
assert "%" in __src__ and "//" in __src__, "Right numbers. Now let // and % work them out."
print("PASS")''',
   hint="An hour has 60 minutes. film // 60 is the full hours.", answer='film = 100\nprint(film // 60)\nprint(film % 60)')),

 dict(id="compare", heading="Questions with a True or False answer",
  words=[["==", "Are they equal?"], ["!=", "Are they different?"], ["<  >", "Smaller than, bigger than"], ["<=  >=", "Smaller or equal, bigger or equal"]],
  idea="A comparison is a question. Python answers it with True or False, which is a bool. Watch the equal signs. One = stores a value in a variable. Two == ask whether both sides are the same. The signs <= and >= also say True when both sides are equal.",
  picture="A ride at the fair has a line painted on the wall. Are you as tall as the line? Yes or no, nothing in between.",
  examples=[
   dict(say="Four questions about the same number.", code='inches = 6\nprint(inches > 5)\nprint(inches == 6)\nprint(inches != 6)\nprint(inches <= 3)'),
   dict(say="Exactly on the line: > says no, >= says yes.", code='age = 16\nprint(age > 16)\nprint(age >= 16)'),
   dict(say="You can compare text too. Capitals matter.", code='color = "Blue"\nprint(color == "blue")\nprint(color.lower() == "blue")'),
   dict(say="Text and a number are never equal, even if they look the same.", code='print("5" == 5)\nprint(int("5") == 5)')],
  mistake=dict(say="Comparing typed text with a number. Python can't tell which one is bigger.", code='age = input("Age? ")\nprint(age >= 16)', fix='age = int(input("Age? "))\nprint(age >= 16)', stdin="17"),
  turn=dict(task="A suitcase may weigh 50 pounds at most. Print True if this one is allowed and False if not. Exactly 50 is still fine.",
   starter='pounds = float(input("Weight? "))\n# print True or False\n', stdin="50",
   tests='''def last(x): return __run__([x]).split("\\n")[-1].replace("Weight?", "").strip()
assert last("40") in ("True", "False"), "The last line should be True or False. Print the comparison itself."
assert last("40") == "True", "40 pounds is allowed, so it should say True. Check which way your sign points."
assert last("60") == "False", "60 pounds is too heavy, so it should say False."
assert last("50") == "True", "Exactly 50 is still allowed. Which sign also says True when both sides are equal?"
print("PASS")''',
   hint="Print the question itself: print(pounds <= 50)", answer='pounds = float(input("Weight? "))\nprint(pounds <= 50)')),

 dict(id="if", heading="if: only when it's True",
  words=[["if ...:", "Runs the lines below it only when the answer is True"], ["block", "The lines that are pushed in by 4 spaces"]],
  idea="An if asks a question and then decides. When the answer is True, Python runs the lines pushed in below it. When it's False, Python skips them. The if line ends with a colon. The lines that belong to it start with 4 spaces, and those spaces are how Python knows what belongs together.",
  picture="It's like a note on the fridge: if the milk is empty, buy more. If it isn't, you just walk past.",
  examples=[
   dict(say="The question is True, so the line runs.", code='temp = 20\nif temp < 32:\n    print("It is freezing. Wear a coat!")', after="Change 20 to 50 and run it again. Now nothing prints."),
   dict(say="The last line has no spaces in front. It always runs.", code='temp = 50\nif temp < 32:\n    print("Wear a coat!")\nprint("Have a nice walk")'),
   dict(say="Two lines can belong to the same if.", code='snow = 9\nif snow > 6:\n    print("Get the shovel")\n    print("Leave early")'),
   dict(say="Change a variable inside the block, and use it after.", code='price = 20\nmember = "yes"\nif member == "yes":\n    price = price - 5\nprint(price)')],
  mistake=dict(say="Forgetting the 4 spaces. Python says it expected an indented block, which means a line pushed in.", code='snow = 9\nif snow > 6:\nprint("Get the shovel")', fix='snow = 9\nif snow > 6:\n    print("Get the shovel")'),
  turn=dict(task="Ask for the battery percent. If it's under 20, print Plug it in. Always print Done at the end, whatever the number is.",
   starter='battery = int(input("Battery percent? "))\n# if it is under 20, print Plug it in\n\nprint("Done")\n', stdin="12",
   tests='''low, high, edge = __run__(["12"]), __run__(["80"]), __run__(["20"])
assert "plug it in" in low.lower(), "At 12 percent it should print Plug it in."
assert "plug it in" not in high.lower(), "At 80 percent it should not say Plug it in. Push that line in by 4 spaces, under an if."
assert "plug it in" not in edge.lower(), "Exactly 20 is not under 20, so nothing extra should print."
assert "done" in low.lower() and "done" in high.lower(), "Done should print every time. Keep it at the left edge, with no spaces in front."
print("PASS")''',
   hint='if battery < 20: with a colon at the end. The next line starts with 4 spaces.', answer='battery = int(input("Battery percent? "))\nif battery < 20:\n    print("Plug it in")\nprint("Done")')),

 dict(id="else", heading="else: the other path",
  words=[["else:", "Runs when the if was False"]],
  idea="Often you want one thing or the other. Put else: under the if, at the same left edge as the if. Its block runs when the answer was False. Exactly one of the two blocks runs, never both. The else has no question of its own, so nothing goes between the word and the colon.",
  picture="At a trail split you go left or right. You can't ski both sides at once.",
  examples=[
   dict(say="20 is under 32, so the first block runs.", code='temp = 20\nif temp < 32:\n    print("It is freezing. Wear a coat!")\nelse:\n    print("No coat needed.")'),
   dict(say="The same code with a warmer day takes the other path.", code='temp = 60\nif temp < 32:\n    print("It is freezing. Wear a coat!")\nelse:\n    print("No coat needed.")'),
   dict(say="Even or odd, with the leftover trick from before.", code='number = int(input("A number? "))\nif number % 2 == 0:\n    print("even")\nelse:\n    print("odd")', stdin="7"),
   dict(say="A bool can be the question all by itself. You don't need == True.", code='is_open = False\nif is_open:\n    print("Come on in")\nelse:\n    print("Closed today")')],
  mistake=dict(say="Giving else a question. It doesn't take one. It simply catches everything that is left.", code='temp = 60\nif temp < 32:\n    print("Coat")\nelse temp >= 32:\n    print("No coat")', fix='temp = 60\nif temp < 32:\n    print("Coat")\nelse:\n    print("No coat")'),
  turn=dict(task="Ask for a secret word. If it's marmot, print Door opens. For anything else, print Try again.",
   starter='word = input("Secret word? ")\n# marmot opens the door, anything else does not\n', stdin="marmot",
   tests='''yes, no = __run__(["marmot"]).lower(), __run__(["badger"]).lower()
assert "door opens" in yes, "With the word marmot it should print Door opens."
assert "try again" not in yes, "With the right word both lines print. Put Try again in an else block."
assert "try again" in no, "With a wrong word it should print Try again."
assert "door opens" not in no, "The door opens for badger too! Check the question after if."
print("PASS")''',
   hint='The question is word == "marmot", with two equal signs.', answer='word = input("Secret word? ")\nif word == "marmot":\n    print("Door opens")\nelse:\n    print("Try again")')),

 dict(id="elif", heading="elif: more than two paths",
  words=[["elif ...:", "Short for else if. Asks another question when the ones above were False"]],
  idea="For three or more paths, put elif between if and else. Python checks the questions from top to bottom. It runs the first block whose answer is True and skips all the rest. So the order matters: put the hardest one to reach on top. The else at the end catches whatever is left.",
  picture="A mail sorter drops each letter in the first slot that fits. Once it has dropped, no other slot gets it.",
  examples=[
   dict(say="4 is not 10 or more. But it is 3 or more, so the second block runs.", code='inches = 4\nif inches >= 10:\n    print("Big snow day")\nelif inches >= 3:\n    print("Sledding day")\nelse:\n    print("Stay inside")'),
   dict(say="14 fits both questions. Only the first one that is True gets to run.", code='inches = 14\nif inches >= 10:\n    print("Big snow day")\nelif inches >= 3:\n    print("Sledding day")\nelse:\n    print("Stay inside")'),
   dict(say="You can have as many elif lines as you need.", code='flag = input("Flag color? ")\nif flag == "green":\n    print("Easy trail")\nelif flag == "blue":\n    print("Medium trail")\nelif flag == "black":\n    print("Hard trail")\nelse:\n    print("Ask at the desk")', stdin="blue")],
  mistake=dict(say="Putting the easy question on top. 14 is also 3 or more, so the big snow day never gets a chance.", code='inches = 14\nif inches >= 3:\n    print("Sledding day")\nelif inches >= 10:\n    print("Big snow day")', fix='inches = 14\nif inches >= 10:\n    print("Big snow day")\nelif inches >= 3:\n    print("Sledding day")', silent=True),
  turn=dict(task="Ask for the hour, from 0 to 23. Before 12 print Morning. Before 18 print Afternoon. Otherwise print Evening.",
   starter='hour = int(input("Hour? "))\n# before 12: Morning\n# before 18: Afternoon\n# otherwise: Evening\n', stdin="15",
   tests='''def last(x):
    t = __run__([x]).lower()
    return [w for w in ("morning", "afternoon", "evening") if w in t]
assert last("9") == ["morning"], "At hour 9 it should print only Morning. It prints: " + " ".join(last("9"))
assert last("15") == ["afternoon"], "At hour 15 it should print only Afternoon. It prints: " + " ".join(last("15"))
assert last("21") == ["evening"], "At hour 21 it should print only Evening. It prints: " + " ".join(last("21"))
assert last("12") == ["afternoon"], "12 is not before 12, so it should be Afternoon."
assert last("18") == ["evening"], "18 is not before 18, so it should be Evening."
print("PASS")''',
   hint="Start with if hour < 12: and go on with elif hour < 18:", answer='hour = int(input("Hour? "))\nif hour < 12:\n    print("Morning")\nelif hour < 18:\n    print("Afternoon")\nelse:\n    print("Evening")')),

 dict(id="combine", heading="and, or, not",
  words=[["and", "True only when both sides are True"], ["or", "True when at least one side is True"], ["not", "Flips True to False, and False to True"], ["15 <= temp <= 40", "Is temp between 15 and 40?"]],
  idea="Real decisions often have two parts. Use and when both parts must be True. Use or when one of them is enough. The word not flips an answer around. To check that a number sits between two others, write it in the middle: 15 <= temp <= 40.",
  picture="To drive you need the key and gas. To pay you need cash or a card.",
  examples=[
   dict(say="Both parts are True, so it's a good ski day.", code='temp = 25\nwind = 10\nif 15 <= temp <= 40 and wind < 20:\n    print("Good ski day")\nelse:\n    print("Stay warm inside")'),
   dict(say="With or, one True is enough.", code='day = "Sunday"\nif day == "Saturday" or day == "Sunday":\n    print("No school")'),
   dict(say="not turns the answer around.", code='raining = False\nprint(not raining)\nif not raining:\n    print("Leave the umbrella")'),
   dict(say="All the mixes with one True and one False.", code='print(True and False)\nprint(True or False)\nprint(not True)')],
  mistake=dict(say="Writing the variable only once. Python reads \"Sunday\" as a question of its own, and text with letters in it counts as True. So this always runs.", code='day = "Monday"\nif day == "Saturday" or "Sunday":\n    print("No school")', fix='day = "Monday"\nif day == "Saturday" or day == "Sunday":\n    print("No school")\nelse:\n    print("School day")', silent=True),
  turn=dict(task="A soup is ready when it cooked at least 30 minutes and it has been salted. Print Ready or Not yet. The answer about salt is yes or no.",
   starter='minutes = int(input("Minutes cooked? "))\nsalted = input("Salted? ")\n# both must be right: Ready, otherwise: Not yet\n', stdin="35\nyes",
   tests='''def got(a, b): return __run__([a, b]).lower()
assert "ready" in got("35", "yes"), "35 minutes and yes should print Ready."
assert "ready" not in got("10", "yes"), "Only 10 minutes, but it says Ready. Both parts have to be True."
assert "ready" not in got("35", "no"), "There is no salt in it, but it says Ready. Both parts have to be True."
assert "not yet" in got("10", "no"), "10 minutes and no salt should print Not yet."
assert "ready" in got("30", "yes"), "At least 30 means 30 counts too."
print("PASS")''',
   hint='Join the two questions: minutes >= 30 and salted == "yes"', answer='minutes = int(input("Minutes cooked? "))\nsalted = input("Salted? ")\nif minutes >= 30 and salted == "yes":\n    print("Ready")\nelse:\n    print("Not yet")')),
]

QUIZ = [
 dict(q="What does this print?", code='eggs = 30\nprint(eggs // 12)\nprint(eggs % 12)', options=["2, 6", "2.5, 6", "6, 2", "3, 0"], answer=0,
      why="30 eggs fill 2 full boxes of 12, and 6 eggs are left over."),
 dict(q="What does this print?", code='print(10 / 5)', options=["2", "2.0", "5.0", "0"], answer=1,
      why="A single slash always gives a decimal number, even when the answer is whole."),
 dict(q="What does this print?", code='print(20 - 2 * 3)', options=["54", "18", "14", "6"], answer=2,
      why="Times goes before minus. 2 * 3 is 6, and 20 minus 6 is 14."),
 dict(q="Which sign asks whether two values are the same?", options=["=", "!=", "=>", "=="], answer=3,
      why="Two equal signs ask a question. One equal sign stores a value."),
 dict(q="What does this print?", code='gate = 3\nprint(gate != 3)', options=["True", "False", "3", "gate"], answer=1,
      why="!= asks if they are different. They are the same, so the answer is False."),
 dict(q="What does this print?", code='books = 5\nif books > 4:\n    print("Too many")\nprint("Next please")', options=["Too many", "Next please", "Too many, Next please", "Next please, Too many"], answer=2,
      why="5 is more than 4, so the block runs. The last line isn't pushed in, so it runs every time."),
 dict(q="What does this print?", code='score = 95\nif score >= 60:\n    print("Pass")\nelif score >= 90:\n    print("Great")\nelse:\n    print("Again")', options=["Pass", "Great", "Pass, Great", "Again"], answer=0,
      why="95 already fits the first question. Python runs that block and skips the rest, so Great can never print."),
 dict(q="What does this print?", code='hungry = False\nlate = True\nprint(hungry or late)\nprint(hungry and late)', options=["True, True", "False, True", "False, False", "True, False"], answer=3,
      why="or needs only one True. and needs both, and hungry is False."),
 dict(q="What happens when this runs?", code='seats = 2\nif seats > 0:\nprint("Come in")', breaks=True, options=["It prints Come in", "It stops with an IndentationError", "It runs but prints nothing at all", "It stops with a NameError"], answer=1,
      why="The line under the if has to be pushed in by 4 spaces. Python stops before it runs anything."),
 dict(q="A camp takes ages 13 to 19, and both of those ages count. Which question is right?", asks="other", options=["13 < age < 19", "age >= 13 or age <= 19", "13 <= age <= 19", "age >= 13 and age < 19"], answer=2,
      why="<= lets in 13 and 19 themselves. The one with or is True for every age, because one side is always True."),
]

ACT = dict(
 match=dict(title="Match the sign to its job", pairs=[["//", "How many full groups fit"], ["%", "What stays left over after dividing"], ["==", "Asks if two values are the same"], ["!=", "Asks if two values are different"], ["and", "Both sides have to be True"], ["or", "One side being True is enough"]]),
 predict=dict(title="What will it print?", intro="Be the computer. Read each program from the top and type exactly what shows on the screen.", items=[
  dict(code='print(9 / 3)\nprint(9 // 3)', hint="Which of the two always gives a number with a point?", why="The single slash gives 3.0. The double slash gives the full groups, 3."),
  dict(code='print(1 + 2 ** 3)\nprint((1 + 2) * 3)', hint="Powers go before plus. Parentheses go before everything.", why="2 ** 3 is 8, plus 1 is 9. In the second line 1 + 2 is 3, times 3 is also 9."),
  dict(code='stamps = 52\npage = 8\nprint(stamps // page)\nprint(stamps % page)', hint="6 pages of 8 hold 48 stamps. How many are left?", why="6 full pages hold 48 stamps, so 4 are left over."),
  dict(code='stars = 3\nif stars >= 5:\n    print("Wow")\nelif stars >= 3:\n    print("Good")\nelif stars >= 1:\n    print("Okay")\nprint("Thanks")', hint="Only the first question that is True gets its block. Then look at the last line's left edge.", why="3 is not 5 or more, but it is 3 or more. Okay is skipped, and Thanks always prints."),
  dict(code='key = True\ncode = False\nprint(key and code)\nprint(key or code)\nprint(not code)', hint="and needs both. or needs one. not flips the answer.", why="Only one of the two is True. So and says False, or says True, and not flips code to True."),
 ]),
 fix=dict(title="Fix the bug", intro="Each program is broken in one place. Run it, read what Python says, and repair it.", items=[
  dict(goal="It should print: Lamp is on", code='lamp = "on"\nif lamp = "on":\n    print("Lamp is on")', tests='assert __out__.strip() == "Lamp is on", "It should say Lamp is on. It says: " + __out__\nassert "==" in __src__, "Keep the if, and make it ask a real question."\nprint("PASS")',
   hint="One equal sign stores. How many equal signs ask a question?", solution='lamp = "on"\nif lamp == "on":\n    print("Lamp is on")', why="Now the if asks whether both sides are the same."),
  dict(goal="It should print the average of the two test scores: 80.0", code='first = 70\nsecond = 90\nprint(first + second / 2)', tests='assert __out__.strip() == "80.0", "It should print 80.0. It prints: " + __out__\nprint("PASS")',
   hint="Python divides before it adds. How do you make the adding go first?", solution='first = 70\nsecond = 90\nprint((first + second) / 2)', why="The parentheses add both scores first. Then the total gets divided."),
  dict(goal="It should say Free shipping only for orders of 35 dollars or more. An order of 12 pays for shipping.", code='order = input("Order total? ")\nif order >= 35:\n    print("Free shipping")\nelse:\n    print("Shipping is 6 dollars")', stdin="12",
   tests='assert "Free" in __run__(["50"]), "An order of 50 should get free shipping."\nassert "6 dollars" in __run__(["12"]), "An order of 12 should pay 6 dollars."\nassert "Free" in __run__(["35"]), "Exactly 35 counts too."\nprint("PASS")',
   hint="What does input() always give you, and can it be compared with 35?", solution='order = float(input("Order total? "))\nif order >= 35:\n    print("Free shipping")\nelse:\n    print("Shipping is 6 dollars")', why="The typed text became a number, so Python can compare it. int() works as well for whole dollars."),
  dict(goal="Only cats and dogs may stay at this hotel. A snake should get: Sorry", code='pet = "snake"\nif pet == "cat" or "dog":\n    print("Welcome")\nelse:\n    print("Sorry")', tests='assert __out__.strip() == "Sorry", "A snake still gets: " + __out__\nassert \'"snake"\' in __src__ and \'"dog"\' in __src__, "Keep the snake and the dog in the code. Only repair the question."\nprint("PASS")',
   hint="The right side of or has to be a whole question of its own.", solution='pet = "snake"\nif pet == "cat" or pet == "dog":\n    print("Welcome")\nelse:\n    print("Sorry")', why="Now both sides compare pet with something, so a snake gets a no both times."),
 ]))

STORY = dict(title="The tubing hill",
 setup=["It's a cold Friday evening. Kofi runs a small snow tubing hill at the edge of town. Kids slide down in big rubber tubes, and a rope pulls them back up.",
        "Last week the crew at the gate made mistakes: a train left half empty, and a kid who was tall enough got sent home crying.",
        "So Kofi has a laptop in the ticket hut now. The crew types in the numbers, and a Python program tells them what to do. You are writing it together before the lights go on."],
 needs="What the gate needs",
 picture=dict(src="img/pic/py-3-story.webp", alt="A snow tubing hill in the evening: tubes at the bottom, a rope lift, and a small ticket hut with lights"),
 steps=[
  dict(happened="The tubes go down in trains of 6. Right now 47 kids are waiting. Kofi wants to know how many full trains to send, and how many kids are left for the next one.",
   see=["waiting holds 47", "The crew reads the full trains first, then the kids who are left"], need="Two whole numbers: full trains, then kids left over.",
   ask="Which line gives both numbers in that order?", codeopts=True,
   options=[dict(t="print(waiting / 6, waiting % 6)", why="The single slash gives 7.8333 and more digits. Nobody can send 0.83 of a train."),
            dict(t="print(waiting % 6, waiting // 6)", why="Both numbers are right, but the kids left over come first. The crew would send 5 trains instead of 7."),
            dict(t="print(waiting // 6, waiting % 6)", why="// counts the full trains, 7 of them. % gives the 5 kids who are left over.")],
   answer=2, check=dict(code="waiting = 47\n@@", tests='assert __out__=="7 5"\nprint("PASS")')),
  dict(happened="The trains run well. Next is the height rule on the sign: riders must be at least 42 inches tall. A girl stands exactly at the line, and the program sends her away.",
   see=["The sign says: at least 42 inches", "She measures 42 inches, not more and not less"], need="Someone who is exactly 42 inches may ride.",
   code='height = 42\nif height > 42:\n    print("You can ride")\nelse:\n    print("Too short")',
   ask="What went wrong?",
   options=[dict(t="The > sign says no when both numbers are the same", why="Right. 42 is not bigger than 42. At least 42 needs >=, which also says yes when they are equal."),
            dict(t="The else block runs every time after an if block", why="else runs only when the if was False. Here it ran because the question gave False, so look at the question."),
            dict(t="The height should be in quotes so it can be compared", why="Quotes would make it text, and Python can't compare text with a number like that. The program would stop.")],
   answer=0),
  dict(happened="Now every rider gets a seat by height. The tall ones sit in the front tube, the others in the middle. A 60 inch rider steps up, and the crew hears two seats at once.",
   see=["The screen shows Front tube and also Middle tube", "Each rider should hear one seat only"], need="Exactly one seat for each rider.",
   code='height = 60\nif height >= 54:\n    print("Front tube")\nif height >= 42:\n    print("Middle tube")\nelse:\n    print("Ride with an adult")',
   ask="Why does the program name two seats?",
   options=[dict(t="The first print needs an else of its own right below it", why="An else there would add one more seat for short riders. The tall rider would still get the second question."),
            dict(t="The second if is a new question, so both blocks can run", why="Yes. 60 passes both. With elif, Python would skip the second question once the first one was True."),
            dict(t="The number 60 is too high for the second question to work", why="60 works fine in both questions. It's bigger than 42 too, and that is why the second line printed.")],
   answer=1),
  dict(happened="It's getting windy. From 20 miles an hour only the slow lanes run. From 35 the whole hill has to close. The wind hits 40, and the program keeps the slow lanes open.",
   see=["The wind meter shows 40", "Both rules are in the program, and there is no error"], need="At 40 miles an hour the screen has to say that the hill is closed.",
   code='wind = 40\nif wind >= 20:\n    print("Slow lanes only")\nelif wind >= 35:\n    print("Hill closed")\nelse:\n    print("All lanes open")',
   ask="What should you change?",
   options=[dict(t="Turn both signs into > so that they are more strict", why="40 is still more than 20, so the first block would still win. The sign isn't the problem here."),
            dict(t="Turn the elif into else so that it always gets a turn", why="else can't have a question, and this program already has one at the end. Python would stop with an error."),
            dict(t="Put the question about 35 above the one with 20", why="Python takes the first question that is True. With 35 on top, strong wind closes the hill, and 25 still gives slow lanes.")],
   answer=2),
  dict(happened="The wind dies down. Kofi has one last rule, for the late ride at 9. Riders need a wristband. They also have to be 10 or older, or have a parent with them.",
   see=["band and parent hold True or False, and age holds a number", "A kid of 12 with no wristband should hear no"], need="A wristband every time, plus one of the other two.",
   ask="Which question fits the rule?", codeopts=True,
   options=[dict(t="if band and (age >= 10 or parent):", why="The wristband has to be there. Inside the parentheses, one of the two is enough. That is Kofi's rule."),
            dict(t="if (band and age >= 10) or parent:", why="Here a parent alone is enough. A kid with a parent but no wristband would get in."),
            dict(t="if band and (age >= 10 and parent):", why="This asks for all three things at once. A 12 year old with a wristband but no parent would hear no.")],
   answer=0, check=dict(code='age = int(input())\nband = input() == "y"\nparent = input() == "y"\n@@\n    print("ride")\nelse:\n    print("no")', stdin="12\ny\nn",
     tests='''def r(*a): return __run__(list(a)).split()[-1]
assert r("12","y","n")=="ride"
assert r("12","n","n")=="no"
assert r("7","y","y")=="ride"
assert r("7","n","y")=="no"
assert r("7","y","n")=="no"
print("PASS")''')),
 ],
 end="The last train slides down at 9:20 with every tube full. The girl from the height line rode six times. Kofi leaves the program running for tomorrow.")

EXERCISE = dict(title="Ski lift ticket price",
 intro="Write the program for the ticket window at a ski lift. It asks two questions and prints the price. Kids under 5 ski free. Ages 5 to 12 pay $30. Ages 13 to 64 pay $60. Ages 65 and up pay $40. On a weekend, every ticket that isn't free costs $10 more.",
 steps=["Ask for the age, as a whole number.", "Ask if it's the weekend. The answer is yes or no.", "Pick the price with if, elif and else.", "If it's the weekend and the price isn't 0, add 10.",
        "Print one line, exactly like this: Ticket: $70"],
 instructions="Ask for the age and if it's the weekend, then print the ticket price.",
 starter='# 1: ask for the age, as a whole number\n\n# 2: ask if it is the weekend (yes or no)\n\n# 3: pick the price with if, elif and else\n\n# 4: weekend adds 10, but free stays free\n\n# 5: print the ticket line\n',
 stdin="30\nyes",
 solution='age = int(input("Age? "))\nweekend = input("Weekend, yes or no? ").strip().lower()\nif age < 5:\n    price = 0\nelif age <= 12:\n    price = 30\nelif age <= 64:\n    price = 60\nelse:\n    price = 40\nif weekend == "yes" and price > 0:\n    price = price + 10\nprint(f"Ticket: ${price}")\n',
 hints=["Start with if age < 5: price = 0. Then use elif age <= 12: for the next group. You don't need to check 5 again.", 'Add the weekend money after the whole if and elif part, at the left edge: if weekend == "yes" and price > 0:', 'The last line is an f-string: print(f"Ticket: ${price}")'],
 tests='''def t(a, w): return __run__([a, w]).split("\\n")[-1].split("? ")[-1].strip()
assert "ticket" in t("30", "no").lower(), "The last line should start with Ticket: and then the price. It says: " + t("30", "no")
for a, w, p in [("30","no",60),("8","no",30),("70","no",40),("3","no",0),("5","no",30),("12","no",30),("13","no",60),("64","no",60),("65","no",40),("30","yes",70),("8","yes",40),("70","yes",50),("3","yes",0)]:
    got = t(a, w)
    assert got == "Ticket: $" + str(p), "Age " + a + " with weekend " + w + " should give Ticket: $" + str(p) + ". It says: " + got
print("PASS")''')
