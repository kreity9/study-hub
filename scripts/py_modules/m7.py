# Module 7. Outputs and error messages are NOT typed here: make_py.py runs every program and fills them in.
MINUTES = 65
GOALS = ["Store things in pairs, and look one up by its name", "Add, change and remove pairs", "Look something up safely when it might be missing",
         "Loop over all the pairs", "Count how often each thing shows up", "Read a list of dictionaries, the shape most real data comes in"]
PICTURE = dict(src="img/pic/py-7.webp", alt="A wall of small wooden drawers in a cabin, each with a brass label holder, one drawer pulled open with wool socks inside",
  text="A dictionary is like this wall of drawers. You go straight to the label you want, and what you need is inside.")

LESSON = [
 dict(id="pairs", heading="Look it up by name",
  words=[["{ }", "A dictionary. Its pairs stand between curly brackets"], ["key", "The name you look something up by"], ["value", "What is stored under that name"], ['prices["large"]', "Gets the value for the key large"]],
  idea="In a list you find things by their place. In a dictionary you find them by name. Each entry is a pair: a key, a colon, and a value. The key is the name you look up, and the value is what you get back. Keys are usually text or numbers, and each key is there only once. The square brackets work like with a list, but now you put the key inside.",
  picture="A phone's contact list. You tap a name, and you get the number. You never have to know that Mom is entry 57.",
  fig=dict(boxes=[dict(name='"small"', value="2.5"), dict(name='"medium"', value="3.0"), dict(name='"large"', value="3.75", note='prices["large"]')], caption="Three keys, and a value behind each one."),
  examples=[
   dict(say="Make one, and ask it for a price.", code='prices = {"small": 2.50, "medium": 3.00, "large": 3.75}\nprint(prices["large"])'),
   dict(say="len() counts the pairs.", code='prices = {"small": 2.50, "medium": 3.00, "large": 3.75}\nprint(len(prices))'),
   dict(say="The key can come out of a variable. Then there are no quotes around it.", code='lifts = {"Summit": "open", "Backside": "closed"}\nname = "Backside"\nprint(f"{name} is {lifts[name]}")'),
   dict(say="Numbers work as keys too, and a value can be a whole list.", code='cabins = {12: ["Ana", "Bo"], 14: ["Cy"]}\nprint(cabins[12])')],
  mistake=dict(say="Asking by place, like with a list. A dictionary looks for a key called 0, and there is none.", code='prices = {"small": 2.50, "large": 3.75}\nprint(prices[0])', fix='prices = {"small": 2.50, "large": 3.75}\nprint(prices["small"])'),
  turn=dict(task="Make a dictionary called legs with two pairs: a dog has 4 legs, and a bird has 2. Then print the legs of the bird, by asking the dictionary.",
   starter='# make the dictionary legs\n\n# print the value for "bird"\n',
   tests='''assert "{" in __src__, "A dictionary starts with a curly bracket: legs = {"
assert "legs" in globals(), "Call the dictionary legs."
assert legs == {"dog": 4, "bird": 2}, "legs should hold dog with 4 and bird with 2. It holds: " + str(legs)
assert __out__.strip() == "2", "It should print 2, only the legs of the bird. It prints: " + (__out__ or "nothing")
assert "legs[" in __src__ or "legs.get" in __src__, "Let the dictionary answer: legs[\\"bird\\"]"
print("PASS")''',
   hint='legs = {"dog": 4, "bird": 2} and then print(legs["bird"])', answer='legs = {"dog": 4, "bird": 2}\nprint(legs["bird"])')),

 dict(id="change", heading="Add, change and remove",
  words=[['stock["hats"] = 6', "Adds hats if the key is new. Changes it if the key is there"], ['del stock["hats"]', "Removes the key and its value"]],
  idea="To add a pair, write the new key in square brackets, an equal sign, and the value. To change a value, write exactly the same thing with a key that's already there. Python replaces the old value and gives no warning. To take a pair out, use del, which is short for delete.",
  picture="A whiteboard with names and phone numbers. Write a new line, wipe a number and write another, or wipe the whole line.",
  examples=[
   dict(say="A new key gets added.", code='stock = {"mittens": 4}\nstock["hats"] = 6\nprint(stock)'),
   dict(say="An old key gets a new value. The 4 is gone.", code='stock = {"mittens": 4, "hats": 6}\nstock["mittens"] = 3\nprint(stock)'),
   dict(say="Use the old value to work out the new one.", code='stock = {"mittens": 4}\nstock["mittens"] = stock["mittens"] - 1\nprint(stock["mittens"])'),
   dict(say="Take a pair out.", code='stock = {"mittens": 4, "hats": 6}\ndel stock["hats"]\nprint(stock)'),
   dict(say="Start empty and fill it up.", code='heights = {}\nheights["Frosty"] = 48\nheights["Olga"] = 60\nprint(heights)')],
  mistake=dict(say="Spelling a key a little differently. Python doesn't complain, it adds a second key.", code='stock = {"mittens": 4}\nstock["Mittens"] = 3\nprint(stock)', fix='stock = {"mittens": 4}\nstock["mittens"] = 3\nprint(stock)', silent=True),
  turn=dict(task="A garage holds 2 bikes and 1 scooter. Somebody buys another bike, so change bikes to 3. Add 4 helmets. The scooter gets sold, so take it out.",
   starter='garage = {"bikes": 2, "scooter": 1}\n# change bikes to 3\n# add helmets with 4\n# take out scooter\n\nprint(garage)\n',
   tests='''assert '"scooter": 1' in __src__, "Leave the first line as it is, and change the dictionary with code."
assert garage.get("bikes") == 3, "bikes should be 3. It is " + str(garage.get("bikes")) + "."
assert garage.get("helmets") == 4, "There should be a key helmets with the value 4."
assert "scooter" not in garage, "The scooter is still there. Take it out with del."
assert garage == {"bikes": 3, "helmets": 4}, "There is something extra in the garage: " + str(garage)
assert __out__.strip(), "Print the garage at the end, so you can see it."
print("PASS")''',
   hint='garage["bikes"] = 3, then the same with "helmets", then del garage["scooter"]', answer='garage = {"bikes": 2, "scooter": 1}\ngarage["bikes"] = 3\ngarage["helmets"] = 4\ndel garage["scooter"]\n\nprint(garage)')),

 dict(id="missing", heading="When the key isn't there",
  words=[["KeyError", "You asked for a key that doesn't exist"], ["stock.get(key, 0)", "Gets the value, or 0 if the key is missing"], ["key in stock", "True if the key is there"]],
  idea="If you ask for a missing key with square brackets, Python stops with a KeyError. There are two safe ways. The word in checks first and says True or False. The tool get() looks it up, and if the key is missing it gives you a second value that you choose. Without that second value, you get None. Use brackets when the key must be there, and get() when it might not be.",
  picture="Ask at a shop for something they don't have. Brackets: the clerk faints. With get(): the clerk says, no, but here's what I can give you.",
  examples=[
   dict(say="mittens are there, scarves are not.", code='stock = {"mittens": 3}\nprint(stock.get("mittens", 0))\nprint(stock.get("scarves", 0))'),
   dict(say="No second value, so None comes back.", code='stock = {"mittens": 3}\nprint(stock.get("scarves"))'),
   dict(say="Check first with in. It looks at the keys, not at the values.", code='stock = {"mittens": 3}\nprint("mittens" in stock)\nprint(3 in stock)'),
   dict(say="Now two different answers.", code='lifts = {"Summit": "open"}\nname = "Moonlight"\nif name in lifts:\n    print(name, "is", lifts[name])\nelse:\n    print("No lift called", name)')],
  mistake=dict(say="Using brackets for a key that might be missing. The whole program stops.", code='stock = {"mittens": 3}\nprint(stock["scarves"])', fix='stock = {"mittens": 3}\nprint(stock.get("scarves", 0))'),
  turn=dict(task="Ask for a country and print its calling code. If the country isn't in the dictionary, print unknown. The program must never stop with an error.",
   starter='codes = {"France": 33, "Japan": 81, "Brazil": 55}\ncountry = input("Country? ")\n# print the code, or unknown\n',
   stdin="Japan",
   tests='''def go(t):
    return __run__([t]).split("? ")[-1].strip().split("\\n")[-1].strip()
assert go("Japan") == "81", "For Japan it should print 81. It prints: " + go("Japan")
assert go("France") == "33", "For France it should print 33. It prints: " + go("France")
assert go("Atlantis") != "None", "For Atlantis it prints None. Give get() a second value: the word unknown."
assert go("Atlantis") == "unknown", "For Atlantis it should print unknown. It prints: " + go("Atlantis")
print("PASS")''',
   hint='get() takes the key and then what you want instead: codes.get(country, "unknown")', answer='codes = {"France": 33, "Japan": 81, "Brazil": 55}\ncountry = input("Country? ")\nprint(codes.get(country, "unknown"))')),

 dict(id="loop", heading="Going through all the pairs",
  words=[["for key in prices:", "Gives you the keys, one per round"], ["prices.items()", "Gives a key and its value together"], ["prices.values()", "Gives only the values"]],
  idea="A plain for loop over a dictionary gives you the keys. Most of the time you want both parts, and then you use items(). Write two names after for: the first one gets the key, the second one gets the value. If you only care about the values, use values(). The pairs come out in the order you added them.",
  picture="Read a menu out loud. Only the dishes, only the prices, or dish and price together.",
  examples=[
   dict(say="Only the keys.", code='prices = {"small": 2, "large": 4}\nfor size in prices:\n    print(size)'),
   dict(say="Key and value together. This is the one you'll use most.", code='prices = {"small": 2, "large": 4}\nfor size, cost in prices.items():\n    print(size, "costs", cost)'),
   dict(say="Add up all the values. sum() can do it in one go.", code='snow = {"Mon": 4, "Tue": 0, "Wed": 7}\nprint(sum(snow.values()))'),
   dict(say="Find the biggest one. Remember the best key and the best value so far.", code='snow = {"Mon": 4, "Tue": 0, "Wed": 7}\nbest = None\nmost = 0\nfor day, inches in snow.items():\n    if inches > most:\n        best = day\n        most = inches\nprint(best)')],
  mistake=dict(say="Leaving out items(). You get only the key, and Python tries to split the word small into two parts.", code='prices = {"small": 2, "large": 4}\nfor size, cost in prices:\n    print(size, cost)', fix='prices = {"small": 2, "large": 4}\nfor size, cost in prices.items():\n    print(size, cost)'),
  turn=dict(task="Print one line for each person, like this: Eva is 34 years old",
   starter='ages = {"Eva": 34, "Hugo": 9, "Lin": 61}\n# one line for each person\n',
   tests='''L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert L, "Nothing printed yet. Start with for name, age in ages.items():"
assert L[0] == "Eva is 34 years old", "The first line should be: Eva is 34 years old. It says: " + L[0]
assert L == ["Eva is 34 years old", "Hugo is 9 years old", "Lin is 61 years old"], "There should be three lines: Eva, Hugo, Lin. There are " + str(len(L)) + "."
assert "for " in __src__, "Right lines. Now let a loop write them."
print("PASS")''',
   hint='for name, age in ages.items(): and then print(f"{name} is {age} years old")', answer='ages = {"Eva": 34, "Hugo": 9, "Lin": 61}\nfor name, age in ages.items():\n    print(f"{name} is {age} years old")')),

 dict(id="count", heading="Count how often things show up",
  words=[["counts.get(x, 0) + 1", "The old count, or 0 if x is new, plus one"]],
  idea="Counting is one of the most common jobs for a dictionary. The key is the thing, and the value is how often you saw it. Start with an empty dictionary and go through your list. For each item, take the old count and add 1. The first time there is no old count, so get() gives you 0. This small pattern turns up everywhere, so it's worth knowing by heart.",
  picture="Tally marks on paper. New thing? Start a new line. Seen before? One more mark behind it.",
  examples=[
   dict(say="Three cocoas and one tea.", code='orders = ["cocoa", "tea", "cocoa", "cocoa"]\ncounts = {}\nfor drink in orders:\n    counts[drink] = counts.get(drink, 0) + 1\nprint(counts)'),
   dict(say="Slowly, one round at a time. Watch it grow.", code='counts = {}\nfor trail in ["blue", "green", "blue"]:\n    counts[trail] = counts.get(trail, 0) + 1\n    print(trail, counts)'),
   dict(say="The same pattern inside a function, so you can use it on any list.", code='def count_all(things):\n    counts = {}\n    for thing in things:\n        counts[thing] = counts.get(thing, 0) + 1\n    return counts\n\nprint(count_all(["hat", "hat", "glove"]))')],
  mistake=dict(say="Adding 1 to a count that isn't there yet. The first round already stops with a KeyError.", code='counts = {}\nfor drink in ["cocoa", "tea"]:\n    counts[drink] = counts[drink] + 1\nprint(counts)', fix='counts = {}\nfor drink in ["cocoa", "tea"]:\n    counts[drink] = counts.get(drink, 0) + 1\nprint(counts)'),
  turn=dict(task="Cars drive by your window. Count how many there are of each color, and print the dictionary at the end.",
   starter='cars = ["red", "gray", "red", "white", "gray", "red"]\nseen = {}\n# go through cars and count each color in seen\n\nprint(seen)\n',
   tests='''assert seen != {}, "seen is still empty. Start with for color in cars:"
assert seen.get("red") != 1, "red is only 1. Take the old count with get() and add 1 to it."
assert seen.get("red") == 3, "There are 3 red cars. seen says " + str(seen.get("red")) + "."
assert seen == {"red": 3, "gray": 2, "white": 1}, "It should be 3 red, 2 gray and 1 white. seen says: " + str(seen)
assert "for " in __src__, "Right numbers. Now let a loop do the counting."
print("PASS")''',
   hint="Inside the loop: seen[color] = seen.get(color, 0) + 1", answer='cars = ["red", "gray", "red", "white", "gray", "red"]\nseen = {}\nfor color in cars:\n    seen[color] = seen.get(color, 0) + 1\n\nprint(seen)')),

 dict(id="records", heading="A list full of dictionaries",
  words=[['resorts[0]["name"]', "Take the first dictionary, then its name"], ["JSON", "A way to write data as text. It looks almost the same as this"]],
  idea="One dictionary can describe one thing: its name, its price, its size. For many things, put many dictionaries into one list. Loop over the list, and each round you hold one dictionary. Then you read its keys. Data from websites and AI tools often comes in this shape. It's called JSON, and you'll see it a lot later on.",
  picture="A box of index cards. Every card has the same lines on it: name, price, size. You go through the box card by card.",
  examples=[
   dict(say="One card per round. Read the keys you need.", code='resorts = [\n    {"name": "Pine Peak", "base": 40},\n    {"name": "Icy Ridge", "base": 55},\n]\nfor resort in resorts:\n    print(resort["name"], resort["base"])'),
   dict(say="First the place in the list, then the key.", code='resorts = [\n    {"name": "Pine Peak", "base": 40},\n    {"name": "Icy Ridge", "base": 55},\n]\nprint(resorts[1]["name"])'),
   dict(say="Add a card. It's a normal list, so append() works.", code='guests = [{"name": "Ana", "nights": 2}]\nguests.append({"name": "Bo", "nights": 5})\nprint(len(guests))\nprint(guests[-1]["nights"])')],
  mistake=dict(say="Asking the whole list for a key. A list only knows places. First take one card out of it.", code='guests = [{"name": "Ana"}, {"name": "Bo"}]\nprint(guests["name"])', fix='guests = [{"name": "Ana"}, {"name": "Bo"}]\nprint(guests[0]["name"])'),
  turn=dict(task="Print the titles of all books with more than 300 pages, one per line.",
   starter='books = [\n    {"title": "Dune", "pages": 612},\n    {"title": "Holes", "pages": 233},\n    {"title": "Emma", "pages": 474},\n]\n# go through the books and print the long ones\n',
   tests='''L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert L, "Nothing printed yet. Start with for book in books:"
assert "{" not in __out__, "It prints the whole card. Read only the title: book[\\"title\\"]"
assert "Holes" not in L, "Holes has 233 pages, so it shouldn't be there."
assert L == ["Dune", "Emma"], "It should print Dune and Emma. It prints: " + ", ".join(L)
assert "for " in __src__ and "300" in __src__, "Right titles. Now let a loop and an if find them."
print("PASS")''',
   hint='if book["pages"] > 300: and then print(book["title"])', answer='books = [\n    {"title": "Dune", "pages": 612},\n    {"title": "Holes", "pages": 233},\n    {"title": "Emma", "pages": 474},\n]\nfor book in books:\n    if book["pages"] > 300:\n        print(book["title"])')),
]

QUIZ = [
 dict(q="What does this print?", code='rooms = {"Tom": 31, "Ivy": 8}\nprint(rooms["Ivy"])', options=["Ivy", "31", "8", "1"], answer=2,
      why="Ivy is the key, and the value stored under it is 8."),
 dict(q="What does this print?", code='farm = {"cow": 2, "goat": 1, "hen": 7}\nprint(len(farm))', options=["3", "10", "6", "7"], answer=0,
      why="len() counts the pairs. It doesn't add up the values."),
 dict(q="What does this print?", code='desk = {"lamp": 1}\ndesk["lamp"] = 4\ndesk["pen"] = 1\nprint(desk)', options=["{'lamp': 1, 'pen': 1}", "{'lamp': 5, 'pen': 1}", "{'pen': 1}", "{'lamp': 4, 'pen': 1}"], answer=3,
      why="lamp was already there, so its value gets replaced. pen is new, so it gets added."),
 dict(q="What happens when this runs?", code='menu = {"soup": 6}\nprint(menu["salad"])', breaks=True, options=["It prints None", "It stops with a KeyError", "It prints 0", "It prints salad"], answer=1,
      why="Square brackets need a key that is there. get() would give back None and go on."),
 dict(q="What does this print?", code='tables = {"A": 3, "B": 5}\nprint(tables.get("C", 0))\nprint(tables.get("A", 0))', options=["0, 0", "None, 3", "0, 3", "3, 0"], answer=2,
      why="C is missing, so you get the 0. A is there, so its own value wins."),
 dict(q="What does this print?", code='airports = {"Rome": "FCO"}\nprint("FCO" in airports)', options=["True", "False", "Rome", "FCO"], answer=1,
      why="in looks at the keys. FCO is a value, and the only key is Rome."),
 dict(q="What does this print?", code='wind = {"north": 2, "south": 5}\nfor x in wind:\n    print(x)', options=["north, south", "2, 5", "north 2, south 5", "0, 1"], answer=0,
      why="A plain loop gives the keys. For both parts you need items()."),
 dict(q="What does this print?", code='seen = {}\nfor letter in "noon":\n    seen[letter] = seen.get(letter, 0) + 1\nprint(seen["o"])', options=["1", "4", "0", "2"], answer=3,
      why="This is the counting pattern. The letter o shows up two times in noon."),
 dict(q="What does this print?", code='films = [{"title": "Up", "year": 2009}, {"title": "Cars", "year": 2006}]\nprint(films[1]["title"])', options=["Up", "2006", "Cars", "2009"], answer=2,
      why="Place 1 is the second card. Its title is Cars."),
 dict(q="cart is a dictionary. Which line takes milk and its value out completely?", asks="other", options=['del cart["milk"]', 'cart["milk"] = 0', 'cart.remove("milk")', 'cart["milk"] = ""'], answer=0,
      why="del removes the whole pair. With an equal sign the key stays, and remove() belongs to lists."),
]

ACT = dict(
 match=dict(title="Match the dictionary word to its job", pairs=[["key", "The name you look something up by"], ["value", "What is stored under a name"], ["get()", "Looks something up and doesn't stop if it's missing"], ["items()", "Gives both halves of each pair in a loop"], ["del", "Takes a pair out for good"], ["KeyError", "What you see after asking for a name that isn't there"]]),
 predict=dict(title="What will it print?", intro="Be the computer. Write the pairs on paper, and change them as you go down the lines.", items=[
  dict(code='fruit = {"apple": 2, "pear": 3}\nprint(fruit["apple"] * 3 + fruit["pear"])', hint="Put in the numbers first: 2 times 3, plus 3.", why="fruit[\"apple\"] is 2 and fruit[\"pear\"] is 3. So it's 6 plus 3."),
  dict(code='drawer = {"pens": 5}\ndrawer["pens"] = drawer["pens"] - 2\ndrawer["clips"] = 10\nprint(drawer["pens"])\nprint(len(drawer))', hint="One value changes, and one new pair comes in.", why="5 minus 2 is 3. With clips there are two pairs now."),
  dict(code='team = {"Al": 4, "Bea": 7}\ntotal = 0\nfor points in team.values():\n    total = total + points\nprint(total)', hint="values() leaves the names out.", why="The loop sees 4 and then 7, and together that's 11."),
  dict(code='color = {"Mo": "blue"}\nprint(color.get("Mo", "none"))\nprint(color.get("Li", "none"))', hint="Who is in there, and who isn't?", why="Mo is there, so you get blue. Li is missing, so you get none."),
  dict(code='counts = {}\nfor word in ["hi", "yo", "hi"]:\n    counts[word] = counts.get(word, 0) + 1\nfor word, n in counts.items():\n    print(word, n)', hint="Make a tally of the words. Each word gets one line at the end.", why="hi was there twice and yo once. They come out in the order they first showed up."),
 ]),
 fix=dict(title="Fix the bug", intro="Each program is broken in one place. Run it, look at what happens, and repair it.", items=[
  dict(goal="It should print the capital of Peru: Lima", code='capital = {"Peru": "Lima", "Kenya": "Nairobi"}\nprint(capital[Peru])', tests='assert __out__.strip() == "Lima", "It should print Lima. It prints: " + (__out__ or "nothing")\nassert "capital[" in __src__ or "capital.get" in __src__, "Let the dictionary give the answer."\nprint("PASS")',
   hint="Without quotes, Python thinks Peru is a variable.", solution='capital = {"Peru": "Lima", "Kenya": "Nairobi"}\nprint(capital["Peru"])', why="The key is text, so it needs quotes."),
  dict(goal="It should print when the shop closes on Sunday: 4", code='closes = {"Saturday": 6, "Sunday": 4}\nday = "sunday"\nprint(closes[day])', tests='assert __out__.strip() == "4", "It should print 4. It prints: " + (__out__ or "nothing")\nassert "closes[" in __src__ or "closes.get" in __src__, "Look the day up in the dictionary."\nprint("PASS")',
   hint="Compare the day and the key, letter by letter.", solution='closes = {"Saturday": 6, "Sunday": 4}\nday = "Sunday"\nprint(closes[day])', why="A key has to match exactly, capitals too. closes[day.title()] works as well."),
  dict(goal="It should add up the bill: 21", code='bill = {"rent a boat": 15, "ice cream": 6}\nowed = 0\nfor cost in bill:\n    owed = owed + cost\nprint(owed)', tests='assert __out__.strip() == "21", "It should print 21. It prints: " + (__out__ or "nothing")\nassert "15" in __src__ and "6" in __src__ and "bill" in __src__.split("owed", 1)[1], "Keep the bill and let the program add it up."\nprint("PASS")',
   hint="What does a plain loop give you, the names or the numbers?", solution='bill = {"rent a boat": 15, "ice cream": 6}\nowed = 0\nfor cost in bill.values():\n    owed = owed + cost\nprint(owed)', why="The plain loop handed over the text rent a boat. values() hands over the numbers."),
  dict(goal="It should count the votes: {'yes': 2, 'no': 1}", code='votes = ["yes", "no", "yes"]\nfor v in votes:\n    result = {}\n    result[v] = result.get(v, 0) + 1\nprint(result)', tests='assert result != {"yes": 1}, "Only the last vote is left. What happens to result in every round?"\nassert result == {"yes": 2, "no": 1}, "There should be 2 yes and 1 no. It says: " + str(result)\nassert __out__.strip(), "Print the result at the end."\nassert "for " in __src__, "Keep the loop and repair it."\nprint("PASS")',
   hint="The dictionary gets emptied in each round. Where should it be made?", solution='votes = ["yes", "no", "yes"]\nresult = {}\nfor v in votes:\n    result[v] = result.get(v, 0) + 1\nprint(result)', why="Make the empty dictionary once, above the loop. Then it remembers the votes from before."),
 ]))

STORY = dict(title="The lost and found desk",
 setup=["Imani runs the lost and found at a big ski lodge. By January the shelves are full of gloves, hats, goggles and one single ski boot.",
        "When a guest asks for something, Imani walks along nine shelves until it turns up. Yesterday that took twenty minutes, and the bus left without the guest.",
        "You sit down at the desk computer. Imani wants to type what was lost and see right away which shelf it's on."],
 needs="What the desk needs",
 picture=dict(src="img/pic/py-7-story.webp", alt="A lost and found counter in a wooden ski lodge, with shelves full of hats, gloves, goggles and a single ski boot"),
 steps=[
  dict(happened="First you have to decide how the program keeps the things. There are about sixty of them on nine shelves, so many things share a shelf.",
   see=["Imani types the name of a thing", "The answer should be a shelf number"], need="Type a thing, get its shelf.",
   ask="How do you store them?",
   options=[dict(t="A dictionary with the shelf as key and the thing as value", why="A key can only be there once. The second thing on shelf 3 would wipe out the first one."),
            dict(t="A dictionary with the thing as key and the shelf as value", why="Imani knows the thing and wants the shelf. So the thing is the key you look up."),
            dict(t="A list with all the things, in the order they came in", why="A list knows places in line, not shelves. Imani would still have to walk around and look.")],
   answer=1),
  dict(happened="It works. Then Imani tidies up and moves the blue scarf from shelf 2 to shelf 5. The program still says 2.",
   see=["The key blue scarf is already in shelves", "Other things are on shelf 2 as well"], need="Blue scarf on shelf 5, and nothing else changes.",
   ask="Which line do you write?", codeopts=True,
   options=[dict(t='shelves["blue scarf"] = 5', why="The key is there already, so its old value 2 gets replaced by 5. Nothing else is touched."),
            dict(t='shelves[2] = "blue scarf"', why="This adds a new key called 2. The blue scarf still has its old shelf, and the lookup says 2."),
            dict(t='shelves.append("blue scarf")', why="append() belongs to lists. A dictionary doesn't have it, so Python stops with an error.")],
   answer=0, check=dict(code='shelves = {"blue scarf": 2, "red glove": 2}\n@@\nprint(shelves)', tests='assert shelves=={"blue scarf": 5, "red glove": 2}\nprint("PASS")')),
  dict(happened="A guest asks for a green hat. Nobody ever handed one in. The program stops with a KeyError, right in front of the guest, and Imani has to start it again.",
   see=["shelves has no key green hat", "This will happen many times a day"], need="Show the shelf, or the words not here. Never stop.",
   ask="What goes inside the print?", codeopts=True,
   options=[dict(t='shelves["green hat"] or "not here"', why="Python looks up the brackets first. The key is missing, so it stops before it ever gets to the or."),
            dict(t='shelves["green hat", "not here"]', why="Now Python looks for one key made of both texts. That one is missing too, and you get another KeyError."),
            dict(t='shelves.get("green hat", "not here")', why="If the key is there you get the shelf. If not, you get your own words, and the program goes on.")],
   answer=2, check=dict(code='shelves = {"blue scarf": 5}\nprint(@@)', tests='assert __out__=="not here"\nprint("PASS")')),
  dict(happened="On Friday, Imani wants a printed page: each thing with its shelf. You write a short loop, but it stops on the first round.",
   see=["The error is on the line with for", "The loop has two names, thing and shelf"], need="One line per thing, with the thing and its shelf.",
   code='shelves = {"blue scarf": 5, "red glove": 2}\nfor thing, shelf in shelves:\n    print(thing, shelf)', breaks=True,
   ask="What has to change?",
   options=[dict(t="Write shelves.values() in the for line, not shelves", why="values() gives only the numbers. There would be no thing to print, and Python can't split a 5 in two."),
            dict(t="Swap the two names, so shelf stands before thing", why="The loop still gets only a key in each round. The names in front don't change what comes out."),
            dict(t="Write shelves.items() in the for line, not shelves", why="Right. A plain loop gives only the key. items() gives the key and the value, one for each name.")],
   answer=2),
  dict(happened="Season's over. The lodge wants to know what people lose most, so it can put up a sign. You have a list of everything that came in. Your first try says 1 for every single thing.",
   see=["lost holds things like glove, hat, glove, glove", "The line in the loop is counts[thing] = 1"], need="glove should be 3 and hat should be 1.",
   ask="Which line belongs in the loop?", codeopts=True,
   options=[dict(t="counts[thing] = counts.get(thing, 0) + 1", why="It takes the old count, or 0 the first time, and adds one. After four things, glove is 3 and hat is 1."),
            dict(t="counts[thing] = counts.get(thing, 1) + 1", why="A new thing would start from 1 and then get one more. Every count would be one too high."),
            dict(t="counts[thing] = counts[thing] + 1", why="In the first round there is no count for glove yet. The brackets stop the program with a KeyError.")],
   answer=0, check=dict(code='lost = ["glove", "hat", "glove", "glove"]\ncounts = {}\nfor thing in lost:\n    @@\nprint(counts)', tests='assert counts=={"glove": 3, "hat": 1}\nprint("PASS")')),
 ],
 end="Gloves win by a mile. The new sign at the bus stop says: do you have both? And the single ski boot finds its owner in April, thanks to a search that took two seconds.")

EXERCISE = dict(title="Cocoa stand orders",
 intro="The cocoa stand writes down every order. At the end of the day you want to know what sold, what sold best, and how much is left on the shelf. Write three functions for that.",
 steps=["count_orders takes a list of drinks. It gives back a dictionary with each drink and how often it was ordered.",
        "most_ordered takes such a dictionary. It gives back the drink with the biggest number, or None if the dictionary is empty.",
        "restock takes inventory, item and amount. It adds amount to what is there, or starts from 0 if the item is new. Then it gives back inventory.",
        "Call each one at the bottom and print what it gives back."],
 instructions="Write three functions that work with dictionaries, then print one call of each.",
 starter='# 1: def count_orders(orders):\n\n\n# 2: def most_ordered(counts):\n\n\n# 3: def restock(inventory, item, amount):\n\n\n# 4: print one call of each\n',
 solution='def count_orders(orders):\n    counts = {}\n    for drink in orders:\n        counts[drink] = counts.get(drink, 0) + 1\n    return counts\n\ndef most_ordered(counts):\n    best = None\n    most = 0\n    for drink, number in counts.items():\n        if number > most:\n            best = drink\n            most = number\n    return best\n\ndef restock(inventory, item, amount):\n    inventory[item] = inventory.get(item, 0) + amount\n    return inventory\n\ntoday = count_orders(["cocoa", "tea", "cocoa"])\nprint(today)\nprint(most_ordered(today))\nprint(restock({"cups": 10}, "cups", 25))\n',
 hints=["count_orders is the counting pattern: counts[drink] = counts.get(drink, 0) + 1. Put return below the loop.", "For most_ordered, start with best = None and most = 0. Loop with items(), and change both when you find a bigger number.", "restock uses the same idea as counting, only with amount where the 1 was."],
 tests='''for f in ["count_orders", "most_ordered", "restock"]:
    assert "def " + f in __src__, "The function " + f + " isn't there yet. Check the spelling of its name."
c = count_orders(["cocoa", "tea", "cocoa", "cocoa"])
assert c is not None, "count_orders gives back nothing. Put return at the end, below the loop."
assert c == {"cocoa": 3, "tea": 1}, "For 3 cocoas and 1 tea it should be {'cocoa': 3, 'tea': 1}. It is " + str(c)
assert count_orders([]) == {}, "With no orders at all, you should get an empty dictionary."
b = most_ordered({"tea": 2, "cocoa": 9, "cider": 4})
assert b != 9, "most_ordered gives back the number. It should give back the name of the drink."
assert b == "cocoa", "cocoa has the biggest number, but most_ordered says " + str(b) + "."
assert most_ordered({}) is None, "For an empty dictionary, most_ordered should give back None."
r = restock({"cups": 10}, "cups", 5)
assert r is not None, "restock gives back nothing. End it with return inventory."
assert r == {"cups": 15}, "10 cups plus 5 more should be 15. It is " + str(r)
assert restock({}, "lids", 7) == {"lids": 7}, "A new item starts from 0, so lids should be 7."
assert __out__.strip(), "The functions are right. Now print one call of each at the bottom."
print("PASS")''')
