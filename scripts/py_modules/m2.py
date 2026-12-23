# Module 2. Outputs and error messages are NOT typed here: make_py.py runs every program and fills them in.
MINUTES = 60
GOALS = ["Ask a question with input() and use the answer", "Turn typed text into a number with int() or float()", "Clean up and count text with strip(), upper(), lower(), title() and len()",
         "Take one letter or a piece out of a word", "Build neat messages with f-strings, and show money with 2 decimals"]
PICTURE = dict(src="img/pic/py-2.webp", alt="A wooden cocoa stand in the snow with a bell, stacked paper cups, a tip jar and a blank order pad on the counter",
  text="A cocoa stand works like this module. Someone gives an order, you write it down neatly, and you hand back a receipt.")

LESSON = [
 dict(id="input", heading="Asking a question",
  words=[["input()", "Shows a question, waits, and gives back what the person typed"]],
  idea="So far your programs only talk. The instruction input() lets them listen. It shows your question, then waits until the person types something and presses Enter. Whatever they typed is handed back to your code, so save it in a variable.",
  picture="It's like a cashier who asks \"Name for the order?\" and then waits with the pen ready.",
  examples=[
   dict(say="Ask for a name, save it, use it.", code='name = input("What is your name? ")\nprint("Welcome,", name)', stdin="Davon", after="Change the name in the box below the code, then run it again."),
   dict(say="Two questions. Python waits at each one before it moves on.", code='drink = input("Drink? ")\nsize = input("Size? ")\nprint("Making a", size, drink)', stdin="cocoa\nlarge"),
   dict(say="The answer can be used more than once.", code='pet = input("Name of your dog? ")\nprint("Sit,", pet)\nprint("Good job,", pet)', stdin="Biscuit"),
   dict(say="Leave a space at the end of your question. Without it, the answer sticks to the question.", code='a = input("Color?")\nb = input("Color? ")\nprint(a, b)', stdin="blue\nred")],
  mistake=dict(say="Asking, but not saving the answer. Python hears it and forgets it right away.", code='input("What is your name? ")\nprint("Welcome,", name)', fix='name = input("What is your name? ")\nprint("Welcome,", name)', stdin="Davon"),
  turn=dict(task="Ask for the person's favorite trail and save the answer. Then print a line that says See you on, followed by the trail they typed.",
   starter='# 1: ask with input() and save the answer\n\n# 2: print See you on, and then the trail\n', stdin="Bear Paw",
   tests='''one, two = __run__(["Bear Paw"]), __run__(["Moonlight"])
assert "input(" in __src__, "Nothing gets asked yet. Use input( with your question inside."
assert "Bear Paw" in one.split("\\n")[-1], "The last line should have the trail that was typed. It says: " + one.split("\\n")[-1]
assert "Moonlight" in two.split("\\n")[-1], "When someone types a different trail, your line still says the old one. Print the variable, not the trail name itself."
assert "see you on" in two.lower(), "The trail shows up. Now add the words See you on before it."
print("PASS")''',
   hint='Save it like this: trail = input("Favorite trail? "). Then print the words, a comma, and trail.', answer='trail = input("Favorite trail? ")\nprint("See you on", trail)')),

 dict(id="int", heading="What people type is always text",
  words=[["int()", "Turns text into a whole number"], ["float()", "Turns text into a decimal number"]],
  idea="Here is the surprise: input() always gives you a string. If someone types 3, you get the text \"3\", not the number 3. Text can't do math. Wrap it in int() to get a whole number, or in float() to get a number with a decimal point.",
  picture="A 5 written on paper is just ink until you punch it into a calculator. Then you can add with it.",
  fig=dict(boxes=[dict(name="text", value='"3"', note="a string"), dict(name="cups", value="3", note="a whole number")], arrow="int(text)", caption="Same looking 3. Only the second one can do math."),
  examples=[
   dict(say="The same 3, twice. As a number it adds. As text it gets glued.", code='text = "3"\ncups = int(text)\nprint(cups + 1)\nprint(text + "1")'),
   dict(say="Most people wrap the question itself. Ask first, turn it into a number, then save it.", code='age = int(input("How old are you? "))\nprint("Next year you will be", age + 1)', stdin="19"),
   dict(say="Use float() when the answer can have a decimal point.", code='miles = float(input("Miles today? "))\nprint(miles + 0.5)', stdin="2.5"),
   dict(say="type() shows what you are holding before and after.", code='answer = input("Lift number? ")\nprint(type(answer))\nprint(type(int(answer)))', stdin="7")],
  mistake=dict(say="Doing math with the typed text. Python won't add a number to a string.", code='cups = input("How many cups? ")\nprint(cups + 1)', fix='cups = int(input("How many cups? "))\nprint(cups + 1)', stdin="3"),
  turn=dict(task="Ask how many pairs of skis there are. Print how many single skis that makes, which is the number times 2.",
   starter='pairs = input("Pairs of skis? ")\n# make pairs a number, then print it times 2\nprint(pairs * 2)\n', stdin="6",
   tests='''last = __run__(["6"]).split("\\n")[-1]
assert "66" not in last, "It printed 66. That is the text 6 repeated twice. Turn the answer into a number with int() first."
assert "12" in last, "For 6 pairs the last line should show 12. It says: " + last
assert "30" in __run__(["15"]).split("\\n")[-1], "It works for 6 but not for 15. Use the typed number, not 6 itself."
print("PASS")''',
   hint='Wrap the question: int(input("Pairs of skis? ")).', answer='pairs = int(input("Pairs of skis? "))\nprint(pairs * 2)')),

 dict(id="methods", heading="Cleaning up text",
  words=[[".strip()", "Removes extra spaces from both ends"], [".upper()  .lower()", "All capitals, or all small letters"], [".title()", "A capital at the start of each word"], ["len()", "Counts the characters"]],
  idea="People type messy answers, with extra spaces or odd capitals. A string comes with its own tools for that, called methods. You write a dot after the string, then the tool's name and brackets. To count characters there is len(), and the string goes inside its brackets.",
  picture="It's like a coat with a zipper and a hood already on it. The tools are part of the coat.",
  examples=[
   dict(say="strip() cuts the spaces off both ends. Spaces in the middle stay.", code='drink = "  hot cocoa  "\nprint(drink.strip())'),
   dict(say="Three ways to change the capitals.", code='trail = "bear paw"\nprint(trail.upper())\nprint(trail.title())\nprint("LOUD".lower())'),
   dict(say="Use two in a row. Python does the left one first, then the next one.", code='name = "   maya LOPEZ "\nprint(name.strip().title())'),
   dict(say="len() counts every character. A space counts too.", code='print(len("snow"))\nprint(len("hot cocoa"))', after="hot cocoa has 8 letters and 1 space, so 9.")],
  mistake=dict(say="Leaving off the brackets. Then you are pointing at the tool, not using it.", code='trail = "bear paw"\nprint(trail.upper + "!")', fix='trail = "bear paw"\nprint(trail.upper() + "!")'),
  turn=dict(task="The sign maker sent this town name with spaces and wrong capitals. Print it as Aspen Falls, using methods and not by typing it yourself.",
   starter='town = "   aSPEN falls  "\nprint(town)\n',
   tests='''assert "aSPEN" in __src__, "Keep the messy town name on the first line. The point is to clean it with code."
assert "Aspen Falls" not in __src__, "You typed the clean name yourself. Let strip() and title() do it."
L = __out__.split("\\n")[-1]
assert L.strip() == "Aspen Falls", "It should say Aspen Falls. It says: " + L
assert L == "Aspen Falls", "The capitals are right, but there are still spaces around it. Add .strip()."
print("PASS")''',
   hint="You need two methods in a row: .strip() and then .title().", answer='town = "   aSPEN falls  "\nprint(town.strip().title())')),

 dict(id="newstring", heading="Methods give you a new string",
  words=[["name = name.upper()", "Makes the new text and saves it in the same box"]],
  idea="A method never changes the text you started with. It makes a new string and hands it back to you. If you don't save the new one or print it, it's gone. To keep it, put it back into a variable.",
  picture="It's like a photocopy with fixes on it. The page you started with stays the same.",
  fig=dict(boxes=[dict(name="name", value='"ana"', note="still the same"), dict(name="big", value='"ANA"', note="the new string")], arrow="name.upper()", caption="The old text stays in its box. The new text needs a box of its own."),
  examples=[
   dict(say="The old text is still there after upper().", code='name = "ana"\nbig = name.upper()\nprint(name)\nprint(big)'),
   dict(say="You can put the new text back in the same variable.", code='city = "  tahoe "\ncity = city.strip()\ncity = city.title()\nprint(city)'),
   dict(say="Clean the answer on the same line that asks for it.", code='color = input("Color? ").strip().lower()\nprint("You picked", color)', stdin="  BLUE ")],
  mistake=dict(say="Using a method on its own line and expecting the variable to change.", code='name = "ana"\nname.upper()\nprint(name)', fix='name = "ana"\nname = name.upper()\nprint(name)', silent=True),
  turn=dict(task="This badge should say MILES, all in capitals. The method runs, but nothing changes. Fix it so the new text is kept.",
   starter='badge = "miles"\nbadge.upper()\nprint(badge)\n',
   tests='''assert '"MILES"' not in __src__ and "'MILES'" not in __src__, "You typed the capitals yourself. Keep miles small and let upper() change it."
assert __out__.strip() == "MILES", "It still says: " + __out__ + ". Save the new text with badge = in front."
print("PASS")''',
   hint="Line 2 makes new text and throws it away. Start the line with badge =", answer='badge = "miles"\nbadge = badge.upper()\nprint(badge)')),

 dict(id="index", heading="Picking one letter",
  words=[["word[0]", "The first letter"], ["word[-1]", "The last letter"], ["index", "The number of a letter's place, counted from 0"]],
  idea="Every letter in a string has a place number, called an index. Counting starts at 0, not 1. Write the index in square brackets to get that one letter. A minus sign counts from the end, so -1 is always the last letter.",
  picture="In many countries the ground floor of a building is floor 0, and you go up one flight to reach floor 1. Letters work the same way.",
  fig=dict(boxes=[dict(name="[0]", value='"s"'), dict(name="[1]", value='"n"'), dict(name="[2]", value='"o"'), dict(name="[3]", value='"w"', note="also [-1]")], caption='The word "snow" has 4 letters. Their places are 0, 1, 2 and 3.'),
  examples=[
   dict(say="First letter, second letter, last letter.", code='word = "snowflake"\nprint(word[0])\nprint(word[1])\nprint(word[-1])'),
   dict(say="Make initials from two names.", code='first = "Davon"\nlast = "Llopis"\nprint(first[0] + last[0])'),
   dict(say="The answer from a person works too.", code='name = input("Name? ")\nprint("Your locker is", name[0].upper())', stdin="maya")],
  mistake=dict(say="Asking for a place that isn't there. A word with 4 letters stops at index 3.", code='word = "snow"\nprint(word[4])', fix='word = "snow"\nprint(word[3])'),
  turn=dict(task="Lockers are marked with the first and last letter of the person's name. Print those two letters next to each other. For Rosa that is Ra.",
   starter='name = "Rosa"\n# print the first letter and the last letter together\n',
   tests='''assert __out__.strip() != "", "Nothing printed yet. Start with print(name[0])."
assert __out__.strip() == "Ra", "For Rosa it should be Ra. It says: " + __out__
assert "[" in "".join(x.split("#")[0] for x in __src__.splitlines()), "You typed the letters yourself. Use name[0] and name[-1]."
print("PASS")''',
   hint="The first letter is name[0] and the last one is name[-1]. Glue them with +.", answer='name = "Rosa"\nprint(name[0] + name[-1])')),

 dict(id="slice", heading="Cutting out a piece",
  words=[["word[0:4]", "From place 0 up to place 4, but not place 4 itself"], ["word[4:]", "From place 4 to the end"], ["word[:4]", "From the start, up to place 4"]],
  idea="To take more than one letter, write two place numbers with a colon between them. That is called a slice. The slice starts at the first number and stops just before the second one. Leave a side empty and Python goes all the way to that end.",
  picture="Think of cutting a loaf of bread. You cut at two marks and keep what is between them.",
  examples=[
   dict(say="Places 0, 1, 2 and 3. Place 4 is left out.", code='word = "snowflake"\nprint(word[0:4])'),
   dict(say="An empty side means go all the way.", code='word = "snowflake"\nprint(word[:4])\nprint(word[4:])'),
   dict(say="Start somewhere in the middle.", code='day = "Saturday"\nprint(day[3:6])', after="Place 3 is u, place 4 is r and place 5 is d. Place 6 is not included."),
   dict(say="The last three letters, whatever the word is.", code='file = "photo.png"\nprint(file[-3:])')],
  mistake=dict(say="Thinking the second number is included. It's where the cut happens, so that letter is left out.", code='month = "December"\nprint(month[0:2])', fix='month = "December"\nprint(month[0:3])', silent=True),
  turn=dict(task="A pass code looks like WT-2041. Print only the part after the dash. Use a slice, so it works for any code of that shape.",
   starter='code = "WT-2041"\nprint(code)\n',
   tests='''assert "WT-2041" in __src__, "Keep the code WT-2041 on the first line."
assert __out__.strip() != "-2041", "Very close. The dash is still there, so start one place later."
assert __out__.strip() == "2041", "It should show 2041. It shows: " + __out__
assert ":" in "".join(x.split("#")[0] for x in __src__.splitlines()), "Use a slice, with a colon inside the square brackets."
print("PASS")''',
   hint="W is place 0, T is 1 and the dash is 2. So the number starts at place 3.", answer='code = "WT-2041"\nprint(code[3:])')),

 dict(id="fstrings", heading="f-strings: sentences with blanks",
  words=[['f"..."', "Text with blanks that Python fills in"], ["{name}", "A blank: Python puts the value here"]],
  idea="Gluing text with + and str() gets messy. An f-string is easier. Put the letter f right before the first quote, then write variable names inside curly braces. Python swaps each one for its value, and numbers are fine too.",
  picture="It's a form letter: Dear {name}, your lesson is at {time}. You write it once and the blanks get filled in.",
  examples=[
   dict(say="The same sentence twice. The second one is much easier to read.", code='name = "Davon"\ncups = 3\nprint(name + " drank " + str(cups) + " cups.")\nprint(f"{name} drank {cups} cups.")'),
   dict(say="You can do math inside the braces.", code='cups = 3\nprint(f"With one more that is {cups + 1} cups.")'),
   dict(say="Methods work inside the braces as well.", code='town = "tracy"\nprint(f"Bus to {town.title()} leaves soon.")'),
   dict(say="Save the finished sentence, then use it later.", code='run = "Bear Paw"\nsnow = 6\nreport = f"{run}: {snow} inches"\nprint(report)\nprint(len(report))')],
  mistake=dict(say="Forgetting the f. Then the braces are just normal characters and print as they are.", code='cups = 3\nprint("I drank {cups} cups")', fix='cups = 3\nprint(f"I drank {cups} cups")', silent=True),
  turn=dict(task="Use one f-string to print: Lift 4 opens at 9. Both numbers must come from the variables.",
   starter='lift = 4\nhour = 9\n# print the sentence with an f-string\n',
   tests='''src = "\\n".join(x.split("#")[0] for x in __src__.splitlines())
assert __out__.strip() != "", "Nothing printed yet. Start with print(f and a quote."
assert "{" not in __out__, "The braces are showing. Put the letter f right before the first quote."
assert __out__.strip().rstrip(".") == "Lift 4 opens at 9", "It should say Lift 4 opens at 9. It says: " + __out__
assert "{lift}" in src and "{hour}" in src, "The sentence is right, but the numbers are typed in. Use {lift} and {hour}."
print("PASS")''',
   hint='Start with print(f"Lift {lift} and keep writing the sentence.', answer='lift = 4\nhour = 9\nprint(f"Lift {lift} opens at {hour}")')),

 dict(id="money", heading="Showing money the right way",
  words=[["{total:.2f}", "Show the number with exactly 2 digits after the point"]],
  idea="Python drops zeros it doesn't need, so 3.50 shows as 3.5. That looks wrong on a receipt. Inside the braces of an f-string, add a colon and .2f after the number. It means: show 2 digits after the decimal point. The dollar sign is just text that you type yourself.",
  picture="A price tag always says $4.00, never $4.0. The .2f is the tag's fixed layout.",
  examples=[
   dict(say="Before and after.", code='price = 3.5\nprint(f"${price}")\nprint(f"${price:.2f}")'),
   dict(say="Do the math and the layout in the same braces.", code='price = 3.5\ncups = 2\nprint(f"Total: ${price * cups:.2f}")'),
   dict(say="Extra digits get rounded away. The number after the point sets how many you keep.", code='miles = 4.6789\nprint(f"{miles:.2f} miles")\nprint(f"{miles:.1f} miles")'),
   dict(say="A small receipt, from question to total.", code='name = input("Name? ").strip().title()\ncount = int(input("How many tickets? "))\nprint(f"{name}: {count} tickets, ${count * 12.5:.2f}")', stdin=" sam\n3")],
  mistake=dict(say="Putting .2f outside the braces. Then Python prints it as text.", code='total = 7.5\nprint(f"Total: ${total}:.2f")', fix='total = 7.5\nprint(f"Total: ${total:.2f}")', silent=True),
  turn=dict(task="Three friends split the cost of a cabin. Print each person's part as money, like this: Each pays $46.67",
   starter='cabin = 140\nfriends = 3\n# print: Each pays $46.67\nprint(cabin / friends)\n',
   tests='''L = __out__.strip().split("\\n")[-1]
assert "46.67" in L, "Each part should show as 46.67. Add :.2f inside the braces. It shows: " + L
assert "$" in L, "The number is right. Now put a dollar sign right before the brace."
assert L == "Each pays $46.67", "Almost. The line should be exactly: Each pays $46.67"
assert "46.67" not in "".join(x.split("#")[0] for x in __src__.splitlines()), "You typed the amount. Let Python work it out from cabin and friends."
print("PASS")''',
   hint='The braces hold the math and the layout: {cabin / friends:.2f}', answer='cabin = 140\nfriends = 3\nprint(f"Each pays ${cabin / friends:.2f}")')),
]

QUIZ = [
 dict(q="Nora runs this and types 8. What happens next?", code='floor = input("Floor? ")\nprint(floor + 2)', breaks=True, options=["It prints 10", "It prints 82", "It stops with a TypeError", "It prints floor2"], answer=2, stdin="8",
      why="input() gives back the text \"8\". Python refuses to add the number 2 to text. int() around the input would fix it."),
 dict(q="What does this print?", code='tag = "  LOST GLOVE "\nprint(tag.strip().lower())', options=["LOST GLOVE", "lost glove", "Lost Glove", "lostglove"], answer=1,
      why="strip() cuts the spaces at both ends and lower() makes the letters small. The space in the middle stays."),
 dict(q="What does this print?", code='river = "Truckee"\nprint(river[1])', options=["T", "u", "r", "e"], answer=2,
      why="Counting starts at 0. T is place 0, so place 1 is r."),
 dict(q="What does this print?", code='sport = "snowboard"\nprint(sport[4:])', options=["snow", "board", "wboard", "oard"], answer=1,
      why="It starts at place 4, which is b, and goes to the end."),
 dict(q="What does this print?", code='gate = "north"\ngate.title()\nprint(gate)', options=["north", "North", "NORTH", "gate"], answer=0,
      why="title() makes a new string, but nobody saved it. The variable gate never changed."),
 dict(q="What does this print?", code='bus = 12\nprint("Take bus {bus}")', options=["Take bus 12", "Take bus bus", "Take bus {bus}", "Take bus"], answer=2,
      why="There is no f before the quote, so the braces are plain text."),
 dict(q="What does this print?", code='fine = 2.5\nprint(f"${fine:.2f}")', options=["$2.5", "$2.50", "$3.00", "$2.5:.2f"], answer=1,
      why=".2f always shows 2 digits after the point, so a zero gets added."),
 dict(q="A form asks for a person's weight, like 150.5. Which line saves it as a number?", asks="other", options=['w = input(float("Weight? "))', 'w = int(input("Weight? "))', 'w = input("Weight? ")', 'w = float(input("Weight? "))'], answer=3,
      why="The question runs first, then float() turns the typed text into a decimal number. int() would break on 150.5."),
 dict(q="What does this print?", code='print(len("ice cave"))', options=["8", "7", "2", "9"], answer=0,
      why="There are 7 letters and 1 space. len() counts every character, and a space is one."),
 dict(q="What does this print?", code='seat = "14"\nprint(seat + "6")', options=["20", "146", "14 6", "seat6"], answer=1,
      why="Both are text, so + glues them together with nothing in between."),
]

ACT = dict(
 predict=dict(title="What will it print?", intro="Be the computer. Read each program from the top and type exactly what shows on the screen.", items=[
  dict(code='flag = "red"\nprint(flag.upper())\nprint(flag)', hint="upper() makes a new string. What is still in flag?", why="The first line shows the new text. flag itself never changed."),
  dict(code='animal = "penguin"\nprint(animal[0])\nprint(animal[-1])', hint="Place 0 is the first letter. Place -1 is the last one.", why="Place 0 is p, and -1 always means the last letter, which is n."),
  dict(code='a = "7"\nb = int(a)\nprint(a + a)\nprint(b + b)', hint="a is text and b is a number. What does + do to each?", why="Text gets glued to 77. Numbers get added to 14."),
  dict(code='song = "Jingle Bells"\nprint(song[7:])\nprint(len(song))', hint="J is place 0, so the space is place 6. Then count every character, with the space.", why="Place 7 is the B, and an empty side means go to the end. The title has 11 letters and 1 space, so 12."),
  dict(code='kids = 4\neach = 1.5\nprint(f"{kids} kids pay ${kids * each:.2f}")', hint="Work out 4 times 1.5 first. Then show it with 2 digits after the point.", why="4 times 1.5 is 6.0, and .2f shows it as 6.00."),
 ]),
 fix=dict(title="Fix the bug", intro="Each program is broken in one place. Run it, read what Python says, and repair it.", items=[
  dict(goal="It should print the year someone turns 100. Someone born in 2007 gets 2107.", code='born = input("Birth year? ")\nprint(born + 100)', stdin="2007",
   tests='assert "2107" in __run__(["2007"]).split("\\n")[-1], "For 2007 the last line should show 2107."\nassert "2090" in __run__(["1990"]).split("\\n")[-1], "For 1990 it should show 2090."\nprint("PASS")',
   hint="input() gives text. What turns text into a whole number?", solution='born = int(input("Birth year? "))\nprint(born + 100)', why="int() turned the typed year into a number, so + could add."),
  dict(goal="It should print the last letter of the password hint, which is y.", code='hint = "Snowy"\nprint(hint[5])', tests='assert __out__.strip() == "y", "It should print y. It printed: " + __out__\nprint("PASS")',
   hint="Snowy has 5 letters, and the first one is place 0. So what is the last place?", solution='hint = "Snowy"\nprint(hint[4])', why="Five letters sit in places 0 to 4. You could also write hint[-1]."),
  dict(goal="It should print: Row 3, Seat 11", code='row = 3\nseat = 11\nprint("Row {row}, Seat {seat}")', tests='assert __out__.strip() == "Row 3, Seat 11", "It should say Row 3, Seat 11. It says: " + __out__\nprint("PASS")',
   hint="The braces are showing up on the screen. What is missing right before the first quote?", solution='row = 3\nseat = 11\nprint(f"Row {row}, Seat {seat}")', why="The f tells Python to fill in the braces."),
  dict(goal="It should print the coach's name with no extra spaces: Coach Kim!", code='coach = "  Kim  "\ncoach.strip()\nprint("Coach " + coach + "!")', tests='assert __out__.strip() == "Coach Kim!", "It should say Coach Kim! It says: " + __out__\nassert "  Kim  " in __src__, "Keep the messy name on line 1 and clean it with strip()."\nprint("PASS")',
   hint="strip() hands back a new string. Is anyone saving it?", solution='coach = "  Kim  "\ncoach = coach.strip()\nprint("Coach " + coach + "!")', why="Now the cleaned text goes back into coach."),
 ]))

STORY = dict(title="The rental counter",
 setup=["It's Saturday at 8 in the morning. Imani runs the counter at a small ski rental shop in the mountains, and a line of families is already at the door.",
        "Until now every rental was written by hand. Last night Imani started a small Python program that asks a few questions and prints a tag for the boots.",
        "The tag has to come out right the first time, because the family behind them is waiting. You are at the laptop next to Imani."],
 needs="What the tag needs",
 picture=dict(src="img/pic/py-2-story.webp", alt="Inside a ski rental shop: racks of skis and boots, a wooden counter with a laptop, and snow behind the window"),
 steps=[
  dict(happened="The first customer, a dad with two kids, says their last name. Imani needs the program to ask for it and remember it for the tag.",
   see=["The program is still empty", "The name is needed again later, on the tag"], need="The typed name has to be kept so later lines can use it.",
   ask="Which line should come first?", codeopts=True,
   options=[dict(t='last = input("Last name? ")', why="It asks, waits, and saves the answer in last. Now any later line can use it."),
            dict(t='print("Last name? ", last)', why="print() only shows things. It doesn't wait for an answer, and last doesn't exist yet, so this stops with a NameError."),
            dict(t='input("Last name? ", last)', why="This doesn't save anything. The answer has to be saved with a variable name and = in front. Here last doesn't exist, so Python stops.")],
   answer=0, check=dict(code="@@\nprint(last)", stdin="Reyes", tests='assert __run__(["Reyes"]).split("\\n")[-1]=="Reyes"\nprint("PASS")')),
  dict(happened="Next the program asks for the shoe size. Boots here run one size bigger than shoes, so Imani adds 1. The dad types 9 and the program stops.",
   see=["The question showed up and the 9 was typed", "The error is on the line with + 1"], need="A 9 has to turn into boot size 10.",
   code='size = input("Shoe size? ")\nprint("Boot size:", size + 1)', stdin="9", breaks=True,
   ask="What went wrong?",
   options=[dict(t="The dad typed 9, but the program can only add to 9.0", why="A 9 is a fine answer. Typing 9.0 would give the same error, because that is also saved as text."),
            dict(t="The typed 9 is text, and text can't be added to a number", why="Right. input() always gives back a string. Put int() around it and 9 + 1 becomes 10."),
            dict(t="The name size is already used by Python for something else", why="size is a normal name you may use. The error talks about str and int, so look at what kind of value is in the box.")],
   answer=1),
  dict(happened="The sizes work now. The second family is in a hurry and types the name with extra spaces and small letters. The tag comes out messy.",
   see=["They typed two spaces, then reyes-cole", "The tag should say REYES-COLE in big letters"], need="Clean capitals on the tag, with no spaces before the name.",
   code='last = "  reyes-cole"\nprint(last)',
   ask="Which line should go between these two?", codeopts=True,
   options=[dict(t="last = last.strip().title()", why="The spaces are gone, but title() gives Reyes-Cole. The tag needs every letter to be a capital."),
            dict(t="print(last.strip().upper())", why="This shows clean text once, but nothing saves it. The next line still prints the messy name, so the tag has both."),
            dict(t="last = last.strip().upper()", why="strip() removes the spaces, upper() makes the capitals, and last = keeps the result.")],
   answer=2, check=dict(code='last = "  reyes-cole"\n@@\nprint(last)', tests='assert __out__=="REYES-COLE"\nprint("PASS")')),
  dict(happened="To keep the shelves in order, each pair of boots gets a short code: the first three letters of the name. Imani's code gives only two letters.",
   see=["The name in the box is REYES", "The shelf label should start with REY"], need="Exactly the first three letters, for any name.",
   code='last = "REYES"\nprint(last[0:2])',
   ask="How should the brackets look?", codeopts=True,
   options=[dict(t="last[1:3]", why="Place 1 is the second letter, so this gives EY. The first letter is at place 0."),
            dict(t="last[0:3]", why="It starts at place 0 and stops just before place 3. That is places 0, 1 and 2: three letters."),
            dict(t="last[0:4]", why="This gives four letters, places 0 to 3. The second number is where the slice stops, and it is left out.")],
   answer=1, check=dict(code='last = "REYES"\nprint(@@)', tests='assert __out__=="REY"\nprint("PASS")')),
  dict(happened="Last comes the price line. A pair costs 27.5 dollars and the dad has 3 pairs. The program should print one line for the tag.",
   see=["price holds 27.5 and pairs holds 3", "The old paper tags always showed prices like $82.50"], need="One line that says: 3 pairs, $82.50",
   ask="Which line prints it that way?", codeopts=True,
   options=[dict(t='print(f"{pairs} pairs, ${price * pairs:.2f}")', why="The f fills in the braces, the math happens inside them, and .2f shows two digits after the point."),
            dict(t='print(f"{pairs} pairs, ${price * pairs}:.2f")', why="The .2f sits outside the braces, so it prints as text: 3 pairs, $82.5:.2f"),
            dict(t='print("{pairs} pairs, ${price * pairs:.2f}")', why="Without the f, nothing gets filled in. The tag would show the braces and the names inside them.")],
   answer=0, check=dict(code='price = 27.5\npairs = 3\n@@', tests='assert __out__=="3 pairs, $82.50"\nprint("PASS")')),
 ],
 end="By noon the line is gone and every pair of boots has a clean tag. Imani tapes the program's first tag above the counter.")

EXERCISE = dict(title="Cocoa stand receipt",
 intro="You run a cocoa stand. Write a program that asks two questions and prints a receipt. A cup of cocoa costs $3.50, and each marshmallow adds $0.25.",
 steps=["Ask for the customer's name. Clean it with strip() and title().", "Ask how many marshmallows they want. Turn the answer into a whole number.", "Work out the total: 3.50 plus 0.25 for each marshmallow.",
        "Print one line, exactly like this: Receipt for Davon: 2 marshmallows, total $4.00"],
 instructions="Ask for a name and a number of marshmallows, then print a receipt line.",
 starter='# 1: ask for the name, and clean it up\n\n# 2: ask how many marshmallows, as a whole number\n\n# 3: total = 3.50 plus 0.25 for each marshmallow\n\n# 4: print the receipt line\n',
 stdin="  davon \n2",
 solution='name = input("Name? ").strip().title()\ncount = int(input("How many marshmallows? "))\ntotal = 3.50 + 0.25 * count\nprint(f"Receipt for {name}: {count} marshmallows, total ${total:.2f}")\n',
 hints=['Put the cleaning right after the question: input("Name? ").strip().title()', "The marshmallow answer needs int() around the whole input(). Then total = 3.50 + 0.25 * count.", 'The last line is one f-string: f"Receipt for {name}: {count} marshmallows, total ${total:.2f}"'],
 tests='''one = __run__(["  davon ", "2"]).split("\\n")[-1].strip()
assert "receipt" in one.lower(), "The last line should be the receipt. It says: " + one
assert "  davon" not in one and "davon" not in one, "Clean the name with strip() and title(). It says: " + one
assert "$4.00" in one, "The total should show as $4.00. It says: " + one
assert one == "Receipt for Davon: 2 marshmallows, total $4.00", "It should say: Receipt for Davon: 2 marshmallows, total $4.00. It says: " + one
two = __run__(["MAYA lopez", "5"]).split("\\n")[-1].strip()
assert two == "Receipt for Maya Lopez: 5 marshmallows, total $4.75", "It works for Davon, but for MAYA lopez with 5 marshmallows it says: " + two
three = __run__(["Bo", "0"]).split("\\n")[-1].strip()
assert three == "Receipt for Bo: 0 marshmallows, total $3.50", "With 0 marshmallows the total should be $3.50. It says: " + three
print("PASS")''')
