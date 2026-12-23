# Module 6. Outputs and error messages are NOT typed here: make_py.py runs every program and fills them in.
MINUTES = 65
GOALS = ["Give a job a name with def, and run it by calling it", "Hand values to a function", "Get an answer back with return, and know how that differs from print",
         "Give a parameter a default value", "Know why names made inside a function stay inside", "Build a bigger job out of small functions"]
PICTURE = dict(src="img/pic/py-6.webp", alt="A small wooden snow machine shed with a hopper on top, a crank on the side and a chute where finished snowballs roll out",
  text="A function is like this machine. Something goes in at the top, the same work happens every time, and something comes out.")

LESSON = [
 dict(id="def", heading="Give a job a name",
  words=[["def", "Starts a new function. It's short for define"], ["say_hello()", "Calls the function, so the lines inside it run"]],
  idea="A function is a block of code with a name. You write it once and use it as often as you like. That saves you from copying lines, and a good name tells you what the job is. Start with def, a name, brackets and a colon, then push the lines below it in. Writing it down does nothing yet. The lines only run when you call the function, which means its name with brackets.",
  picture="A recipe card in a drawer. Writing the card doesn't make soup. Someone has to say: make the soup.",
  examples=[
   dict(say="Make it once, call it twice.", code='def say_hello():\n    print("Hello from the ski lodge!")\n\nsay_hello()\nsay_hello()'),
   dict(say="A function can hold several lines. The line without spaces in front is not part of it.", code='def open_lift():\n    print("Check the brakes")\n    print("Start the motor")\n\nopen_lift()\nprint("Good morning")'),
   dict(say="You can call it in a loop too.", code='def snowflake():\n    print("*  *  *")\n\nfor i in range(3):\n    snowflake()'),
   dict(say="Look at the order. Python skips over the def and starts with the first line that isn't pushed in.", code='def lunch():\n    print("Soup is ready")\n\nprint("Skiing")\nlunch()\nprint("Skiing again")')],
  mistake=dict(say="Calling a function above the place where you made it. Python reads from top to bottom and doesn't know the name yet.", code='ring_bell()\n\ndef ring_bell():\n    print("Ding dong")', fix='def ring_bell():\n    print("Ding dong")\n\nring_bell()'),
  turn=dict(task="Write a function called clap that prints Clap! Then call it three times.",
   starter='# make the function clap\n\n# call it three times\n',
   tests='''assert "def clap" in __src__, "Start with def clap(): and push the print below it in."
L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert L, "The function is there, but nobody calls it. Write clap() on its own line, without spaces in front."
assert L[0] == "Clap!", "Each line should say Clap! It says: " + L[0]
assert len(L) == 3, "It should print three lines. There are " + str(len(L)) + "."
print("PASS")''',
   hint="def clap(): with print(\"Clap!\") pushed in below it. Then clap() on three lines.", answer='def clap():\n    print("Clap!")\n\nclap()\nclap()\nclap()')),

 dict(id="params", heading="Hand something to a function",
  words=[["parameter", "The name inside the brackets of the def line. An empty box that waits for a value"], ["argument", "The value you hand over when you call the function"]],
  idea="So far the function did the exact same thing each time. Often you want the same job with different values. Put a name inside the brackets of the def line. That name is a parameter. When you call the function, you put a value in the brackets, and that value is an argument. Python fills the boxes in order, first to first and second to second.",
  picture="A form with a blank line that says name. The blank line is the parameter. What you write on it is the argument.",
  fig=dict(boxes=[dict(name="name", value='"Sam"', note="1st argument"), dict(name="drink", value='"tea"', note="2nd argument")], caption='What happens when you call greet("Sam", "tea").'),
  examples=[
   dict(say="One parameter. A new value in each call.", code='def greet(name):\n    print(f"Hi {name}, welcome to the lodge!")\n\ngreet("Davon")\ngreet("Sam")'),
   dict(say="Two parameters, with a comma between them.", code='def serve(name, drink):\n    print(f"{name}, here is your {drink}!")\n\nserve("Davon", "hot cocoa")\nserve("Sam", "tea")'),
   dict(say="A variable works as an argument too. Its value gets handed over.", code='def melt(inches):\n    print(inches - 2, "inches left")\n\nsnow = 9\nmelt(snow)'),
   dict(say="Even a whole list can be an argument.", code='def roll_call(names):\n    for name in names:\n        print(name, "is here")\n\nroll_call(["Ana", "Bo"])')],
  mistake=dict(say="Handing over too few values. There are two boxes here and only one gets filled.", code='def serve(name, drink):\n    print(f"{name}, here is your {drink}!")\n\nserve("Sam")', fix='def serve(name, drink):\n    print(f"{name}, here is your {drink}!")\n\nserve("Sam", "tea")'),
  turn=dict(task="Write a function called seat with two parameters, name and row. It should print a line like: Omar sits in row 4",
   starter='# write the function seat here\n\n\nseat("Omar", 4)\nseat("Lucy", 12)\n',
   tests='''assert "def seat" in __src__, "Start with def seat(name, row):"
L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert L, "Nothing printed. The function needs a print inside it, and the two calls at the bottom have to stay."
assert "Omar" in L[0], "Use the parameter name in your print, not a fixed word. The first line says: " + L[0]
assert L[0] == "Omar sits in row 4", "The first line should be: Omar sits in row 4. It says: " + L[0]
assert len(L) > 1 and L[1] == "Lucy sits in row 12", "The second line should be: Lucy sits in row 12."
print("PASS")''',
   hint='An f-string helps: print(f"{name} sits in row {row}")', answer='def seat(name, row):\n    print(f"{name} sits in row {row}")\n\nseat("Omar", 4)\nseat("Lucy", 12)')),

 dict(id="return", heading="return gives you the answer",
  words=[["return x", "Hands x back to the line that called the function"], ["None", "Python's word for nothing"]],
  idea="With print() you see a number on the screen, but the program can't use it again. With return, the function hands the number back. Then you can save it in a variable, print it, or do more math with it. A function without return hands back None, which means nothing. If you'll need the answer later, use return.",
  picture="You ask a friend for the price of a ticket. If they shout it across the room, that's print. If they write it on a note and give it to you, that's return.",
  examples=[
   dict(say="The answer goes into a variable.", code='def double(n):\n    return n * 2\n\nboots = double(4)\nprint(boots)'),
   dict(say="A call can stand anywhere a value can stand, even inside another call.", code='def double(n):\n    return n * 2\n\nprint(double(5) + 1)\nprint(double(double(3)))'),
   dict(say="Text, True or False, and lists can be handed back as well.", code='def is_frozen(temp):\n    return temp <= 32\n\nif is_frozen(20):\n    print("Careful, ice!")'),
   dict(say="No return here. So the variable gets None.", code='def shout(word):\n    print(word.upper())\n\nanswer = shout("snow")\nprint(answer)')],
  mistake=dict(say="Doing the math but forgetting return. The answer gets thrown away.", code='def cost(tickets):\n    tickets * 45\n\nprint(cost(2))', fix='def cost(tickets):\n    return tickets * 45\n\nprint(cost(2))', silent=True),
  turn=dict(task="Write a function called to_minutes that takes hours and gives back the minutes. The last line uses it to work out a film of 2 hours and 15 minutes.",
   starter='# write to_minutes here: 1 hour is 60 minutes\n\n\nprint(to_minutes(2) + 15)\n',
   tests='''assert "def to_minutes" in __src__, "Start with def to_minutes(hours):"
assert "return" in __src__, "The last line does math with the answer. So the function has to hand it back with return."
assert to_minutes(3) == 180, "to_minutes(3) should give back 180. It gives back " + str(to_minutes(3)) + "."
assert __out__.strip() == "135", "It should print 135. It prints: " + __out__
print("PASS")''',
   hint="Inside the function: return hours * 60", answer='def to_minutes(hours):\n    return hours * 60\n\nprint(to_minutes(2) + 15)')),

 dict(id="ends", heading="return is also the exit",
  words=[["return", "Hands the answer back, and the function is over"]],
  idea="As soon as Python reaches a return, the function ends. The lines below it don't run any more. That's useful together with if. Handle one case, return, and you're out. Whatever comes after it is only for the cases that are left. So a function can have more than one return, but each call uses only one.",
  picture="The checkout at a shop. Once you've paid and you have your bag, you leave. You don't stand in the other lines as well.",
  examples=[
   dict(say="Warm days never get to the last line.", code='def advice(temp):\n    if temp > 60:\n        return "T-shirt"\n    return "Wear a coat"\n\nprint(advice(70))\nprint(advice(20))'),
   dict(say="Three cases, three exits.", code='def trail_for(level):\n    if level == 1:\n        return "green"\n    if level == 2:\n        return "blue"\n    return "black"\n\nprint(trail_for(2))\nprint(trail_for(3))'),
   dict(say="It even leaves a loop. The first match is enough.", code='def first_big(snow):\n    for inches in snow:\n        if inches >= 5:\n            return inches\n    return 0\n\nprint(first_big([2, 6, 9]))\nprint(first_big([1, 2]))')],
  mistake=dict(say="Writing a line below return at the same depth. Python never gets there, and there's no error message.", code='def pack(item):\n    return "Packed: " + item\n    print("Bag is closed")\n\nprint(pack("hat"))', fix='def pack(item):\n    print("Bag is closed")\n    return "Packed: " + item\n\nprint(pack("hat"))', silent=True),
  turn=dict(task="The zoo is free for children under 6. Everybody else pays 18. Write a function called entry that takes an age and gives back 0 or 18.",
   starter='# write entry here\n\n\nprint(entry(4))\nprint(entry(6))\n',
   tests='''assert "def entry" in __src__, "Start with def entry(age):"
assert entry(4) is not None, "entry(4) gives back nothing. Use return, not print."
assert entry(4) == 0, "A child of 4 is free, so entry(4) should be 0. It is " + str(entry(4)) + "."
assert entry(30) == 18, "entry(30) should be 18. It is " + str(entry(30)) + "."
assert entry(6) == 18, "Under 6 means 5 or younger. A child of 6 pays, so entry(6) should be 18."
print("PASS")''',
   hint="if age < 6: return 0. Then below the if, return 18.", answer='def entry(age):\n    if age < 6:\n        return 0\n    return 18\n\nprint(entry(4))\nprint(entry(6))')),

 dict(id="defaults", heading="A value for when you say nothing",
  words=[["default value", "What a parameter gets if you leave that argument out"], ['greet(drink="tea")', "Hands over a value by the name of its box"]],
  idea="Sometimes one value is right nearly every time. Give the parameter that value on the def line, with an equal sign. If you leave the argument out, Python uses the default. If you hand one over, yours wins. Parameters with a default have to come after the ones without. You can also write the name in the call, like drink=\"tea\", so it's clear which box you mean.",
  picture="You order a burger and it comes with fries, unless you say salad.",
  examples=[
   dict(say="Nothing handed over, so the default is used.", code='def greet(name="friend"):\n    return "Hi " + name\n\nprint(greet())\nprint(greet("Davon"))'),
   dict(say="First the one you must give, then the one with a default.", code='def rent(days, price=30):\n    return days * price\n\nprint(rent(2))\nprint(rent(2, 25))'),
   dict(say="With names, you can skip the boxes you don't want to touch.", code='def cocoa(size="small", topping="cream"):\n    return f"{size} cocoa with {topping}"\n\nprint(cocoa())\nprint(cocoa(topping="mint"))')],
  mistake=dict(say="Putting the default first. Python wants the parameters without a default at the front, and doesn't even start.", code='def rent(price=30, days):\n    return days * price\n\nprint(rent(2))', fix='def rent(days, price=30):\n    return days * price\n\nprint(rent(2))'),
  turn=dict(task="Most people order a medium pizza. Write a function called pizza that gives back a line like: One medium pizza. With pizza(\"large\") it should give back: One large pizza",
   starter='# write pizza here\n\n\nprint(pizza())\nprint(pizza("large"))\n',
   tests='''assert "def pizza" in __src__, "Start with def pizza( ): and put a parameter with a default in the brackets."
L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert "None" not in L, "It prints None. The function should hand the line back with return."
assert L[0] == "One medium pizza", "pizza() should give back: One medium pizza. It says: " + L[0]
assert pizza("small") == "One small pizza", "pizza(\\"small\\") should give back: One small pizza. It says: " + str(pizza("small"))
print("PASS")''',
   hint='def pizza(size="medium"): and then return an f-string with {size} in it.', answer='def pizza(size="medium"):\n    return f"One {size} pizza"\n\nprint(pizza())\nprint(pizza("large"))')),

 dict(id="local", heading="What happens inside stays inside",
  words=[["local variable", "A variable made inside a function. It's gone when the function is done"], ["NameError", "Python doesn't know that name here"]],
  idea="A variable you make inside a function is local. It only exists while the function runs. Code outside can't see it, and if you try to use it, you get a NameError. That sounds strict, but it helps you. Two functions can both use the name total without getting in each other's way. So hand values in through the brackets, and get the answer out with return.",
  picture="A hotel room. What's on your table is only there while you stay, and the room next door has its own table.",
  examples=[
   dict(say="height is gone after the call. Its value came out with return.", code='def make_snowman():\n    height = 48\n    return height\n\nsize = make_snowman()\nprint(size)'),
   dict(say="Same name, two different boxes. The one outside doesn't change.", code='def dig():\n    depth = 10\n    return depth\n\ndepth = 3\nprint(dig())\nprint(depth)'),
   dict(say="Hand the value in, get the new one out, and save it.", code='def add_snow(depth):\n    return depth + 4\n\ndepth = 3\ndepth = add_snow(depth)\nprint(depth)')],
  mistake=dict(say="Using a name from inside the function on the outside.", code='def make_snowman():\n    height = 48\n\nmake_snowman()\nprint(height)', fix='def make_snowman():\n    height = 48\n    return height\n\nheight = make_snowman()\nprint(height)'),
  turn=dict(task="This program should print 57, the phone's price with the case. It stops with a NameError. Repair it with return and a variable.",
   starter='def with_case(phone):\n    full = phone + 7\n\nwith_case(50)\nprint(full)\n',
   tests='''src = "".join(x.split("#")[0] for x in __src__.splitlines())
assert "return" in src, "full only lives inside the function. Hand it back with return."
assert with_case(100) == 107, "with_case(100) should give back 107. It gives back " + str(with_case(100)) + "."
assert __out__.strip() == "57", "It should print 57. It prints: " + (__out__ or "nothing")
print("PASS")''',
   hint="Add return full at the end of the function. Then save the call: full = with_case(50)", answer='def with_case(phone):\n    full = phone + 7\n    return full\n\nfull = with_case(50)\nprint(full)')),

 dict(id="small", heading="Small functions work together",
  words=[["helper", "A small function that does one job for another function"]],
  idea="A good function does one small job and has a clear name. Bigger programs are made of functions that call other functions. If something breaks, you only have to look in one small place. A function can hand back anything you know: numbers, text, True or False, and lists too.",
  picture="A restaurant kitchen. One cook cuts, one fries, one puts it on the plate. Nobody does the whole dinner alone.",
  examples=[
   dict(say="advice() asks is_cold() for help.", code='def is_cold(temp):\n    return temp < 32\n\ndef advice(temp):\n    if is_cold(temp):\n        return "Wear a coat"\n    return "T-shirt weather"\n\nprint(advice(20))\nprint(advice(70))'),
   dict(say="A small helper cleans one name. The bigger one uses it on a whole list and hands back a new list.", code='def clean(name):\n    return name.strip().title()\n\ndef clean_all(names):\n    result = []\n    for name in names:\n        result.append(clean(name))\n    return result\n\nprint(clean_all([" ana", "BO "]))'),
   dict(say="Read the last line from the inside out: first days(), then price().", code='def days(weeks):\n    return weeks * 7\n\ndef price(days):\n    return days * 30\n\nprint(price(days(2)))')],
  mistake=dict(say="Forgetting the brackets when you call the helper. Without them you get the function itself, not its answer.", code='def is_open():\n    return False\n\nif is_open:\n    print("Come in")\nelse:\n    print("Closed")', fix='def is_open():\n    return False\n\nif is_open():\n    print("Come in")\nelse:\n    print("Closed")', silent=True),
  turn=dict(task="The function square is ready. Write square_all, which takes a list of numbers and gives back a new list with the square of each. Let it call square.",
   starter='def square(n):\n    return n * n\n\n# write square_all here\n\n\nprint(square_all([1, 2, 3]))\n',
   tests='''assert "def square_all" in __src__, "Start with def square_all(nums):"
got = square_all([1, 2, 3])
assert got is not None, "square_all gives back nothing. Put return at the end, below the loop."
assert got != [1], "Only the first number came back. The return sits inside the loop, so the function ends too soon."
assert got == [1, 4, 9], "square_all([1, 2, 3]) should be [1, 4, 9]. It is " + str(got) + "."
assert square_all([5]) == [25], "square_all([5]) should be [25]."
assert __src__.count("square(") >= 2, "Right numbers. Now let square_all call square for each one."
print("PASS")''',
   hint="Start with an empty list, append(square(n)) for each n, and return the list after the loop.", answer='def square(n):\n    return n * n\n\ndef square_all(nums):\n    result = []\n    for n in nums:\n        result.append(square(n))\n    return result\n\nprint(square_all([1, 2, 3]))')),
]

QUIZ = [
 dict(q="What does this print?", code='def bark():\n    print("Woof")\n\nbark()\nprint("Cat")\nbark()', options=["Woof, Cat", "Woof, Woof, Cat", "Woof, Cat, Woof", "Cat"], answer=2,
      why="The def lines only write the job down. Then the three lines at the bottom run in order."),
 dict(q="Which line starts a function called pack, with one parameter?", asks="other", options=["def pack(bag):", "function pack(bag):", "def pack[bag]:", "pack = def(bag):"], answer=0,
      why="First def, then the name, round brackets with the parameter, and a colon at the end."),
 dict(q="What does this print?", code='def half(n):\n    return n / 2\n\nprint(half(half(20)))', options=["10.0", "5.0", "20", "2.5"], answer=1,
      why="The inside call runs first and hands back 10.0. Then half of that is 5.0."),
 dict(q="What does this print?", code='def loud(word):\n    print(word + "!")\n\nx = loud("Hey")\nprint(x)', options=["Hey!", "Hey!, Hey!", "Hey!, x", "Hey!, None"], answer=3,
      why="The function prints Hey! on its own. It has no return, so x holds None."),
 dict(q="What does this print?", code='def side(food="rice"):\n    return "with " + food\n\nprint(side("beans"))\nprint(side())', options=["with beans, with rice", "with rice, with rice", "with beans, with beans", "with rice, with beans"], answer=0,
      why="The first call hands over beans, and that wins. The second call hands over nothing, so the default is used."),
 dict(q="What does this print?", code='def reset():\n    lives = 9\n\nlives = 4\nreset()\nprint(lives)', options=["9", "13", "4", "None"], answer=2,
      why="The lives inside reset() is a local variable. The one outside never changes."),
 dict(q="What happens when this runs?", code='def paint():\n    color = "red"\n\npaint()\nprint(color)', breaks=True, options=["It prints red", "It stops with a NameError", "It prints None", "It prints color"], answer=1,
      why="color only exists while paint() runs. Outside of it, Python doesn't know the name."),
 dict(q="What does this print?", code='def step(n):\n    return n + 1\n    print("Almost there")\n\nprint(step(3))', options=["Almost there, 4", "4, Almost there", "3", "4"], answer=3,
      why="return ends the function. The line below it never runs."),
 dict(q="What does this print?", code='def left_over(total, used):\n    return total - used\n\nprint(left_over(3, 10))', options=["7", "-7", "13", "10"], answer=1,
      why="Python fills the boxes in order. total gets 3 and used gets 10, and 3 minus 10 is -7."),
 dict(q="A function works out the miles to an island. You want to add the way back afterwards. What should it do with the miles?", asks="other", options=["Print it", "Save it in a local variable", "Return it", "Take it as a parameter"], answer=2,
      why="Only return hands the miles to the line that called the function. A printed or local value can't be used outside."),
]

ACT = dict(
 match=dict(title="Match the function word to what it means", pairs=[["def", "Starts a new function"], ["call", "Runs a function that is already made"], ["parameter", "The empty box named on the def line"], ["argument", "The value you put in the brackets of a call"], ["return", "Hands the answer back and ends the function"], ["default value", "Gets used if you leave something out"], ["local variable", "Lives only while the function runs"]]),
 predict=dict(title="What will it print?", intro="Be the computer. Jump into the function at each call, and come back with the answer.", items=[
  dict(code='def stamp(word):\n    return "[" + word + "]"\n\nprint(stamp("paid"))\nprint(stamp("sent") + "ok")', hint="The function puts a bracket on each side. Then the last line glues ok to the answer.", why="stamp(\"sent\") hands back [sent], and ok goes right behind it."),
  dict(code='def add(a, b):\n    return a + b\n\nx = add(2, 3)\nprint(add(x, 10))', hint="What is in x? That goes into the first box of the next call.", why="x is 5. Then 5 plus 10 is 15."),
  dict(code='def bus(people, seats=40):\n    return seats - people\n\nprint(bus(10))\nprint(bus(10, 15))', hint="How many seats are there if nobody says a number?", why="The first call uses 40 seats, so 30 are free. The second one hands over 15, so 5 are free."),
  dict(code='def size(n):\n    if n > 10:\n        return "big"\n    return "small"\n\nprint(size(10))\nprint(size(11))', hint="Is 10 more than 10?", why="10 is not more than 10, so the first call goes on to small. 11 is big."),
  dict(code='def grow(n):\n    n = n + 1\n    return n\n\nn = 5\ngrow(n)\nprint(n)\nprint(grow(n))', hint="The n inside is a different box. And does anybody save the answer of the first call?", why="Nobody saves the first answer, so n outside is still 5. The last line prints the answer itself, 6."),
 ]),
 fix=dict(title="Fix the bug", intro="Each program is broken in one place. Run it, look at what happens, and repair it.", items=[
  dict(goal="It should print: Doors open at 9", code='def notice():\n    print("Doors open at 9")\n\nnotice', tests='assert __out__.strip(), "Still nothing on the screen. The function is made, but is it called?"\nassert __out__.strip() == "Doors open at 9", "It should print: Doors open at 9. It prints: " + __out__\nassert "def notice" in __src__, "Keep the function and call it."\nprint("PASS")',
   hint="Look at the last line. What is missing after the name?", solution='def notice():\n    print("Doors open at 9")\n\nnotice()', why="Only the brackets make a call. The name alone does nothing."),
  dict(goal="It should print the size of a carpet that is 4 by 3: 12", code='def area(wide, long):\n    wide * long\n\nprint(area(4, 3))', tests='assert __out__.strip() != "None", "It still prints None. The function does the math but doesn\'t hand it back."\nassert __out__.strip() == "12", "It should print 12. It prints: " + __out__\nassert area(5, 2) == 10, "area(5, 2) should give back 10."\nprint("PASS")',
   hint="None means the function handed back nothing.", solution='def area(wide, long):\n    return wide * long\n\nprint(area(4, 3))', why="The math was right. Without return, the answer never left the function."),
  dict(goal="It should print: Taxi for Jo", code='taxi("Jo")\n\ndef taxi(name):\n    print("Taxi for " + name)', tests='assert __out__.strip() == "Taxi for Jo", "It should print: Taxi for Jo. It prints: " + (__out__ or "nothing")\nassert "def taxi" in __src__, "Keep the function. It only stands in the wrong place."\nprint("PASS")',
   hint="Python reads from top to bottom. Does it know taxi on line 1?", solution='def taxi(name):\n    print("Taxi for " + name)\n\ntaxi("Jo")', why="Make the function first, call it after. Now Python knows the name."),
  dict(goal="It should add up all the points in the list: 12", code='def add_points(points):\n    total = 0\n    for p in points:\n        total = total + p\n        return total\n\nprint(add_points([3, 4, 5]))', tests='assert __out__.strip() != "3", "It still stops after the first number. When does the function reach return?"\nassert __out__.strip() == "12", "It should print 12. It prints: " + __out__\nassert add_points([1, 1, 1, 1]) == 4, "It should work for other lists too. add_points([1, 1, 1, 1]) should be 4."\nprint("PASS")',
   hint="return ends the function, and it stands inside the loop.", solution='def add_points(points):\n    total = 0\n    for p in points:\n        total = total + p\n    return total\n\nprint(add_points([3, 4, 5]))', why="With return below the loop, all rounds are done before the answer goes out."),
 ]))

STORY = dict(title="The sleigh ride booth",
 setup=["Noa sells sleigh rides from a small wooden booth next to the forest. A ride costs 12 dollars per person, and on Saturdays the line goes around the corner.",
        "A cousin wrote the ticket program years ago. It works out the price in four different places, with the same math copied each time.",
        "This morning Noa charged a family the old price by mistake. You have an hour before the booth opens, and you clean the program up."],
 needs="What the booth needs",
 picture=dict(src="img/pic/py-6-story.webp", alt="A red wooden sleigh with lanterns standing in the snow beside a small ticket booth at the edge of a pine forest"),
 steps=[
  dict(happened="Last week the price went up from 10 to 12 dollars. Noa changed three of the four places and missed one. That's how the family got the old price.",
   see=["The same math stands in four places", "The price will change again next winter"], need="One place to change, and all four spots get the new price.",
   ask="How do you change the program?",
   options=[dict(t="Put the math in one function, and call it in all four places", why="Yes. Next winter Noa changes one number inside the function, and every call uses it."),
            dict(t="Put a comment next to the math in each of the four places", why="A comment helps you find the spots, but there are still four numbers to change by hand."),
            dict(t="Put the four copies next to each other at the top of the file", why="They're easier to see there. But it's still four copies, and one can be missed again.")],
   answer=0),
  dict(happened="You write the function, and it looks fine for one family. Then two families want to pay together, and the program stops.",
   see=["24 and 36 show up on the screen", "After that comes an error on the line with the plus sign"], need="Both prices added up to one total.",
   code='def price(people):\n    print(people * 12)\n\ntotal = price(2) + price(3)\nprint(total)', breaks=True,
   ask="Why can't Python add the two prices?",
   options=[dict(t="A function can only be called one time in the same line of code", why="You can call it as often as you like in a line. The numbers 24 and 36 show that both calls ran."),
            dict(t="The function shows the number, but it doesn't hand it back", why="Right. Both calls give back None, and None plus None doesn't work. With return, the total is 60."),
            dict(t="The name total has to be made inside the function first", why="A total made inside would be local, and gone after the call. The line with the plus sign is the right place.")],
   answer=1),
  dict(happened="With return, it works. Now Noa wants to take a few dollars off for people from the village. That's maybe one guest in twenty. All the other calls look like price(2), and nobody wants to touch them.",
   see=["Four calls in the program hand over only the number of people", "A village family of 3 gets 6 dollars off"], need="The old calls keep working, and price(3, 6) takes 6 dollars off.",
   ask="Which first line do you give the function?", codeopts=True,
   options=[dict(t="def price(people, off):", why="Now every call has to hand over two values. All the old calls like price(2) would stop with an error."),
            dict(t="def price(off=0, people):", why="A parameter with a default can't stand in front of one without. Python refuses to start the program."),
            dict(t="def price(people, off=0):", why="If nobody says anything, 0 dollars come off. The old calls work, and the village gets its price.")],
   answer=2, check=dict(code='@@\n    return people * 12 - off\n\nprint(price(2), price(3, 6))', tests='assert __out__=="24 30"\nprint("PASS")')),
  dict(happened="One more rule: a group of 10 or more rides for a fixed 100 dollars. You add it to the function. A school class of 12 comes to the window, and the screen asks for 144.",
   see=["There is no error message", "Small groups get the right price"], need="12 people should pay 100 dollars.",
   code='def price(people):\n    return people * 12\n    if people >= 10:\n        return 100\n\nprint(price(12))',
   ask="What is wrong with the function?",
   options=[dict(t="It has two returns, and a function can only have one", why="Two returns are fine, as long as Python can get to both. Each call then uses one of them."),
            dict(t="It leaves at the first return, before the group rule", why="Yes. The first return ends the function every time. Put the group rule above it, and the class pays 100."),
            dict(t="It should ask for more than 10, not for 10 or more", why="12 is more than 10 either way, so that wouldn't change the price for this class.")],
   answer=1),
  dict(happened="The booth is open, and the line moves fast. In the evening Noa wants the total of the day. The function below adds up the list, but the last line says that total isn't known.",
   see=["day_total adds up the list and ends with return total", "The last line of the program is print(total)"], need="The day's total, ready for the last line to print.",
   code='def day_total(rides):\n    total = 0\n    for money in rides:\n        total = total + money\n    return total\n\nrides = [24, 30, 100]\nday_total(rides)\nprint(total)', breaks=True,
   ask="Which line belongs right before print(total)?", codeopts=True,
   options=[dict(t="total = day_total(rides)", why="The function hands the sum back, and you save it under a name outside. Now the last line prints 154."),
            dict(t="rides = day_total(rides)", why="The sum gets saved, but under the name rides. The last line still asks for total, and nobody made that."),
            dict(t="print(day_total(rides))", why="This shows the sum once, but doesn't save it. The next line still asks for a total that doesn't exist.")],
   answer=0, check=dict(code='def day_total(rides):\n    total = 0\n    for money in rides:\n        total = total + money\n    return total\n\nrides = [24, 30, 100]\n@@\nprint(total)', tests='assert __out__=="154"\nprint("PASS")')),
 ],
 end="Noa turns off the lanterns and counts the cash box twice. It matches your number to the dollar. The last sleigh of the night is empty, so you two get a free ride home.")

EXERCISE = dict(title="Ski trip helpers",
 intro="You're planning a ski trip with friends. Write three small functions that answer the questions everybody keeps asking. All three hand their answer back with return.",
 steps=["ticket_total takes price, count and discount_percent, in that order. The discount is 0 if you leave it out. It gives back price times count, minus the discount in percent, rounded to 2 decimals.",
        "is_good_ski_day takes temp_f and wind_mph. It gives back True if the temperature is from 15 to 40, with both ends included, and the wind is under 20. Otherwise False.",
        'snowman_summary takes name and height_inches, which is 48 if you leave it out. It gives back a line like "Frosty stands 48 inches tall."',
        "Call each function once at the bottom and print what it gives back."],
 instructions="Write three functions that use return, then print one call of each.",
 starter='# 1: def ticket_total(price, count, discount_percent=0):\n\n\n# 2: def is_good_ski_day(temp_f, wind_mph):\n\n\n# 3: def snowman_summary(name, height_inches=48):\n\n\n# 4: print one call of each\n',
 solution='def ticket_total(price, count, discount_percent=0):\n    total = price * count\n    total = total - total * discount_percent / 100\n    return round(total, 2)\n\ndef is_good_ski_day(temp_f, wind_mph):\n    return temp_f >= 15 and temp_f <= 40 and wind_mph < 20\n\ndef snowman_summary(name, height_inches=48):\n    return f"{name} stands {height_inches} inches tall."\n\nprint(ticket_total(45, 2, 10))\nprint(is_good_ski_day(28, 5))\nprint(snowman_summary("Frosty"))\n',
 hints=["Ten percent of the total is total * 10 / 100. Take that away from the total, then round(total, 2).", "A comparison already is True or False, so you can return it directly. Join the three parts with and.", 'The default goes on the def line. Then return an f-string with {name} and {height_inches}.'],
 tests='''for f in ["ticket_total", "is_good_ski_day", "snowman_summary"]:
    assert "def " + f in __src__, "The function " + f + " isn't there yet. Check the spelling of its name."
t = ticket_total(10, 3)
assert t is not None, "ticket_total gives back nothing. Use return, not print."
assert t == 30, "ticket_total(10, 3) should be 30, with no discount. It is " + str(t) + "."
assert ticket_total(50, 2, 25) == 75, "ticket_total(50, 2, 25) should be 75.0. It is " + str(ticket_total(50, 2, 25)) + "."
assert ticket_total(19.99, 3, 10) == 53.97, "ticket_total(19.99, 3, 10) should be 53.97. Did you round to 2 decimals?"
assert is_good_ski_day(28, 5) == True, "28 degrees with little wind is a good ski day. It should be True."
assert is_good_ski_day(15, 5) == True and is_good_ski_day(40, 5) == True, "15 and 40 degrees both still count as good."
assert is_good_ski_day(14, 5) == False and is_good_ski_day(41, 5) == False, "14 is too cold and 41 is too warm. Both should be False."
assert is_good_ski_day(28, 20) == False, "The wind has to be under 20. At exactly 20 it should be False."
s = snowman_summary("Frosty")
assert s == "Frosty stands 48 inches tall.", "snowman_summary(\\"Frosty\\") should be: Frosty stands 48 inches tall. It is: " + str(s)
assert snowman_summary("Olga", 60) == "Olga stands 60 inches tall.", "With 60 handed over, the line should say 60 inches."
assert __out__.strip(), "The functions are right. Now print one call of each at the bottom."
print("PASS")''')
