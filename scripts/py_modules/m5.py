# Module 5. Outputs and error messages are NOT typed here: make_py.py runs every program and fills them in.
MINUTES = 65
GOALS = ["Keep many things in one list, and count them", "Take one item or a piece out of a list", "Add, change and remove items", "Get the sum, the biggest and a sorted copy, and check what is in a list",
         "Loop over a list with or without numbers, and make a real copy"]
PICTURE = dict(src="img/pic/py-5.webp", alt="A wooden rack inside a warm cabin with a row of winter boots and gloves on hooks, each in its own place",
  text="A list is like this rack. Many things in one place, each with its own spot, and you can add or take away.")

LESSON = [
 dict(id="list", heading="Many things in one box",
  words=[["[ ]", "A list. Its items stand between square brackets, with commas"], ["len(gear)", "Counts the items in the list"]],
  idea="Up to now, one variable held one thing. A list holds many things in one variable. Put them in square brackets with commas between them. The items can be text, numbers or a mix, and they stay in the order you gave. To count them, use len(), just like with letters.",
  picture="It's a shopping list on the fridge. One piece of paper, many lines.",
  examples=[
   dict(say="Make a list, print it, and count it.", code='toppings = ["marshmallow", "cinnamon", "chocolate"]\nprint(toppings)\nprint(len(toppings))'),
   dict(say="Numbers don't need quotes. A list can mix different kinds.", code='snow = [2, 5, 0, 7]\nboots = ["Kim", 9.5, True]\nprint(snow)\nprint(boots)'),
   dict(say="An empty list is fine. You'll fill it later.", code='found = []\nprint(found)\nprint(len(found))'),
   dict(say="Did somebody type a line with commas? split() cuts it into a list.", code='line = "hat,scarf,gloves"\nparts = line.split(",")\nprint(parts)\nprint(len(parts))', after="The items from split() are always text.")],
  mistake=dict(say="Forgetting a comma between two strings. Python glues them into one item without a warning.", code='colors = ["red" "blue", "green"]\nprint(len(colors))', fix='colors = ["red", "blue", "green"]\nprint(len(colors))', silent=True),
  turn=dict(task="Make a list called pets with the three strings cat, dog and fish, in that order. Print the list, and then print how many there are.",
   starter='# make the list pets\n\n# print the list, then print how many items it has\n',
   tests='''L = __out__.split("\\n")
assert "pets" in __src__, "Call the list pets, so the check can find it."
assert L[0].strip() == "['cat', 'dog', 'fish']", "The first line should be the whole list. It says: " + L[0]
assert len(L) > 1 and L[1].strip() == "3", "The second line should be how many there are. Use len(pets)."
assert "len(" in __src__, "Let len() do the counting."
print("PASS")''',
   hint='pets = ["cat", "dog", "fish"] and then two prints.', answer='pets = ["cat", "dog", "fish"]\nprint(pets)\nprint(len(pets))')),

 dict(id="index", heading="Getting one item, or a few",
  words=[["gear[0]", "The first item"], ["gear[-1]", "The last item"], ["gear[1:3]", "A new list with the items at places 1 and 2"], ["IndexError", "You asked for a place that isn't there"]],
  idea="You already know this from strings. Places start at 0, and -1 is the last one. A slice like [1:3] gives you a new list. It starts at place 1 and stops before place 3. When you ask for a place that doesn't exist, Python stops with an IndexError.",
  picture="Mailboxes in a hallway. You don't carry the whole wall home, you open one box by its number.",
  fig=dict(boxes=[dict(name="[0]", value='"hat"'), dict(name="[1]", value='"scarf"'), dict(name="[2]", value='"gloves"', note="also [-1]")], caption="Three items, but the last place is 2."),
  examples=[
   dict(say="First, last, and a slice from the middle.", code='toppings = ["marshmallow", "cinnamon", "chocolate", "mint"]\nprint(toppings[0])\nprint(toppings[-1])\nprint(toppings[1:3])'),
   dict(say="Use an item in a sentence.", code='runs = ["Bear Paw", "Moonlight"]\nprint(f"First we ski {runs[0]}.")'),
   dict(say="The first two, whatever is in the list.", code='line = ["Ana", "Bo", "Cy", "Di"]\nprint(line[:2])'),
   dict(say="One item is a string. A slice is always a list, even with one item in it.", code='line = ["Ana", "Bo"]\nprint(line[0])\nprint(line[0:1])')],
  mistake=dict(say="Using the count as the place. Three items sit at places 0, 1 and 2.", code='gear = ["hat", "scarf", "gloves"]\nprint(gear[3])', fix='gear = ["hat", "scarf", "gloves"]\nprint(gear[2])'),
  turn=dict(task="Runners cross the line in this order. Print the winner on the first line. On the second line, print the runner who came last. It should work for a list of any length.",
   starter='runners = ["Iris", "Paul", "Noor", "Jude", "Vera"]\n# line 1: the winner\n# line 2: the last one\n',
   tests='''L = [x.strip() for x in __out__.split("\\n") if x.strip()]
src = "".join(x.split("#")[0] for x in __src__.splitlines())
assert L, "Nothing printed yet. Start with print(runners[0])"
assert L[0] != "Paul", "Paul is second. Places start at 0."
assert L[0] == "Iris", "The first line should be Iris. It says: " + L[0]
assert len(L) > 1 and L[1] == "Vera", "The second line should be Vera."
assert "[4]" not in src, "That works for five runners. Use -1, so it works for any number of them."
print("PASS")''',
   hint="The first is at place 0. The last one is at place -1.", answer='runners = ["Iris", "Paul", "Noor", "Jude", "Vera"]\nprint(runners[0])\nprint(runners[-1])')),

 dict(id="grow", heading="Adding and changing items",
  words=[["append(x)", "Adds x at the end"], ["insert(0, x)", "Adds x at place 0, and the others move over"], ["gear[0] = x", "Puts x where the old item was"]],
  idea="A list can change after you make it. The word for that is mutable. This is different from a string, where every tool gives you new text. The tool append() puts an item at the end. The tool insert() puts it at the place you choose. To swap one item for another, write its place and an equal sign.",
  picture="Coats on a row of hooks. You hang up one more, squeeze one in, or swap one out. It's still the same row.",
  examples=[
   dict(say="New items go to the end.", code='gear = ["hat", "scarf"]\ngear.append("gloves")\nprint(gear)'),
   dict(say="insert() takes two things: the place first, then the item.", code='gear = ["hat", "scarf"]\ngear.insert(0, "boots")\nprint(gear)'),
   dict(say="Swap one item. Nothing moves.", code='gear = ["boots", "hat"]\ngear[0] = "snow boots"\nprint(gear)'),
   dict(say="Start empty and fill the list in a loop.", code='names = []\nfor i in range(3):\n    names.append(input("Name? "))\nprint(names)', stdin="Ana\nBo\nCy")],
  mistake=dict(say="Saving the answer of append(). It changes the list itself and hands back None, which means nothing.", code='gear = ["hat"]\ngear = gear.append("scarf")\nprint(gear)', fix='gear = ["hat"]\ngear.append("scarf")\nprint(gear)', silent=True),
  turn=dict(task="The band plays two songs. Add Blue Moon at the end. Then change the first song to Sunrise. Don't type a new list.",
   starter='songs = ["Rainy Day", "Home"]\n# add "Blue Moon" at the end\n# change the first song to "Sunrise"\nprint(songs)\n',
   tests='''assert '"Rainy Day", "Home"' in __src__, "Leave the first line as it is, and change the list with code."
assert "Blue Moon" in __out__, "Blue Moon isn't in the list yet. Use append()."
assert "Rainy Day" not in __out__, "Rainy Day is still there. Put Sunrise at place 0 with songs[0] ="
assert __out__.strip() == "['Sunrise', 'Home', 'Blue Moon']", "It should print Sunrise, Home, Blue Moon. It prints: " + __out__
print("PASS")''',
   hint='songs.append("Blue Moon") and then songs[0] = "Sunrise"', answer='songs = ["Rainy Day", "Home"]\nsongs.append("Blue Moon")\nsongs[0] = "Sunrise"\nprint(songs)')),

 dict(id="remove", heading="Taking items out",
  words=[["remove(x)", "Finds x and deletes it. Only the first one, if there are more"], ["pop()", "Takes out the last item and hands it to you"], ["pop(0)", "Takes out the item at place 0"]],
  idea="There are two ways to take something out. Use remove() when you know what it is. Use pop() when you know where it is. With empty brackets, pop() takes the last item. It also hands you the item, so you can save it in a variable and use it.",
  picture="With a deck of cards, remove() is \"find the queen and throw it away\". And pop() is \"draw one card and look at it\".",
  examples=[
   dict(say="By name.", code='gear = ["boots", "hat", "scarf"]\ngear.remove("scarf")\nprint(gear)'),
   dict(say="The last one. Save what pop() hands you.", code='gear = ["boots", "hat", "gloves"]\nlast = gear.pop()\nprint(last)\nprint(gear)'),
   dict(say="A waiting line. The first person gets served.", code='line = ["Ana", "Bo", "Cy"]\nnow = line.pop(0)\nprint("Serving", now)\nprint("Still waiting:", line)'),
   dict(say="Keep going until nobody is left.", code='line = ["Ana", "Bo"]\nwhile len(line) > 0:\n    print("Serving", line.pop(0))\nprint("Closed")')],
  mistake=dict(say="Removing something that isn't there. Python stops with a ValueError.", code='gear = ["boots", "hat"]\ngear.remove("scarf")\nprint(gear)', fix='gear = ["boots", "hat"]\nif "scarf" in gear:\n    gear.remove("scarf")\nprint(gear)'),
  turn=dict(task="A baker has a stack of trays. Take the last tray off the stack and save it in top. Print top on the first line, and the trays that are left on the second line.",
   starter='trays = ["rolls", "bagels", "muffins"]\n# take the last tray off and save it in top\n\n# print top, then print trays\n',
   tests='''L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert len(L) >= 2, "It should print two lines: the tray you took, and then the list."
assert L[0] == "muffins", "The first line should be muffins, the last tray. It says: " + L[0]
assert L[1] == "['rolls', 'bagels']", "Two trays should be left. The second line says: " + L[1]
assert "pop(" in __src__, "Use pop(), which takes the tray off and hands it to you."
print("PASS")''',
   hint="pop() with empty brackets takes the last one: top = trays.pop()", answer='trays = ["rolls", "bagels", "muffins"]\ntop = trays.pop()\nprint(top)\nprint(trays)')),

 dict(id="tools", heading="Ask a list a question",
  words=[["x in gear", "True if x is in the list"], ["sum()  min()  max()", "The total, the smallest, the biggest"], ["sorted(x)", "A new list in order. The old one stays the same"], ["reverse=True", "Biggest first"]],
  idea="Python has tools that look at a whole list at once. The word in asks if something is there and answers True or False. For numbers there are sum(), min() and max(). The tool sorted() gives you a new list in order and leaves the old one alone. Add reverse=True to put the biggest first.",
  picture="A coach with a sheet of times doesn't read it line by line. One look: best time, worst time, total.",
  examples=[
   dict(say="Three quick answers.", code='inches = [4, 9, 1, 6]\nprint(sum(inches))\nprint(min(inches))\nprint(max(inches))'),
   dict(say="Is it in there?", code='gear = ["hat", "scarf"]\nprint("hat" in gear)\nprint("boots" in gear)\nif "boots" not in gear:\n    print("Go get your boots")'),
   dict(say="Sorted both ways. Look at the last line: the old list didn't change.", code='inches = [4, 9, 1, 6]\nprint(sorted(inches))\nprint(sorted(inches, reverse=True))\nprint(inches)'),
   dict(say="An average is the sum divided by the count.", code='inches = [4, 9, 1, 6]\nprint(sum(inches) / len(inches))'),
   dict(say="The two best scores: sort, then cut.", code='scores = [70, 95, 88]\nbest = sorted(scores, reverse=True)\nprint(best[:2])')],
  mistake=dict(say="Calling sorted() and not keeping what it gives you. The old list is still in the old order.", code='inches = [4, 9, 1]\nsorted(inches)\nprint(inches)', fix='inches = [4, 9, 1]\ninches = sorted(inches)\nprint(inches)', silent=True),
  turn=dict(task="These are the prices of a dinner. Print the most expensive one, then the total, then the prices from low to high. One line each.",
   starter='prices = [12, 30, 8, 15]\n# line 1: the highest price\n# line 2: the total\n# line 3: sorted from low to high\n',
   tests='''L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert len(L) == 3, "It should print three lines. There are " + str(len(L)) + "."
assert L[0] == "30", "The first line should be 30, the highest price. It says: " + L[0]
assert L[1] == "65", "The second line should be the total, 65. It says: " + L[1]
assert L[2] == "[8, 12, 15, 30]", "The third line should be the sorted list. It says: " + L[2]
assert "[12, 30, 8, 15]" in __src__, "Leave the list in its old order and let the tools do the work."
print("PASS")''',
   hint="max(prices), sum(prices) and sorted(prices), each in a print.", answer='prices = [12, 30, 8, 15]\nprint(max(prices))\nprint(sum(prices))\nprint(sorted(prices))')),

 dict(id="loop", heading="Going through a list",
  words=[["for x in gear:", "One item per round"], ["enumerate(gear, start=1)", "Gives a number and the item together"]],
  idea="A for loop and a list belong together. Each round, the loop variable holds the next item. If you also want a number in front, use enumerate(). It gives you two things each round, the number and the item. It counts from 0, so add start=1 to count like people do.",
  picture="A teacher takes attendance. Name after name, down the page, with a number next to each.",
  examples=[
   dict(say="One line for each item.", code='for flavor in ["vanilla", "mint", "mocha"]:\n    print("Cocoa flavor:", flavor)'),
   dict(say="With numbers. Two names after for: first the number, then the item.", code='lifts = ["Bunny Hill", "Summit", "Backside"]\nfor number, name in enumerate(lifts, start=1):\n    print(number, name)'),
   dict(say="Add up only the ones you want.", code='daily_snow = [2, 5, 0, 7]\nbig = 0\nfor inches in daily_snow:\n    if inches >= 5:\n        big = big + inches\nprint(big)'),
   dict(say="Build a new list from an old one.", code='names = [" ana ", "BO"]\nclean = []\nfor name in names:\n    clean.append(name.strip().title())\nprint(clean)')],
  mistake=dict(say="Using the item as if it were its place. Here day is already the snow, not a number of a day.", code='snow = [2, 5, 7]\nfor day in snow:\n    print(snow[day])', fix='snow = [2, 5, 7]\nfor day in snow:\n    print(day)'),
  turn=dict(task="Print the dinner menu with numbers, starting at 1. The first line should be: 1 soup",
   starter='menu = ["soup", "pasta", "cake"]\n# print the number and the dish on each line\n',
   tests='''L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert L, "Nothing printed yet. Start with for number, dish in enumerate(menu, start=1):"
assert L[0] != "0 soup", "It starts at 0. Add start=1 inside enumerate( )."
assert L == ["1 soup", "2 pasta", "3 cake"], "It should print 1 soup, 2 pasta and 3 cake. The first line says: " + L[0]
assert "for " in __src__, "Right lines. Now let a loop write them."
print("PASS")''',
   hint="for number, dish in enumerate(menu, start=1): and then print(number, dish)", answer='menu = ["soup", "pasta", "cake"]\nfor number, dish in enumerate(menu, start=1):\n    print(number, dish)')),

 dict(id="sort", heading="sort() and sorted() are not the same",
  words=[["nums.sort()", "Puts the list itself in order. Gives back None"], ["sorted(nums)", "Gives back a new list in order"]],
  idea="These two look alike and trip up almost everybody. With nums.sort() the list itself changes. It hands back None, so there is nothing to save. With sorted(nums) the list stays as it was, and you get a new one that you do have to save. Pick one and stick with it.",
  picture="Tidy your own desk, and the desk is tidy. That's sort(). Or ask for a neat drawing of the desk. That's sorted(), and the desk is still a mess.",
  examples=[
   dict(say="sort() on its own line. The list itself is now in order.", code='nums = [3, 1, 2]\nnums.sort()\nprint(nums)'),
   dict(say="sorted() with an equal sign. Now you have both.", code='nums = [3, 1, 2]\nordered = sorted(nums)\nprint(nums)\nprint(ordered)'),
   dict(say="Both work on text too, and go from A to Z.", code='names = ["Mia", "Ben", "Zoe"]\nnames.sort()\nprint(names)')],
  mistake=dict(say="Writing x = nums.sort(). The list gets sorted, but x is None and useless.", code='nums = [3, 1, 2]\nx = nums.sort()\nprint(x)', fix='nums = [3, 1, 2]\nx = sorted(nums)\nprint(x)', silent=True),
  turn=dict(task="The page prints None where the cities should be. Fix it, so the first line shows the cities from A to Z. The second line must still show the old order.",
   starter='trip = ["Rome", "Athens", "Lima"]\nordered = trip.sort()\nprint(ordered)\nprint(trip)\n',
   tests='''L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert L[0] != "None", "It still prints None. sort() gives nothing back. Which one gives back a new list?"
assert L[0] == "['Athens', 'Lima', 'Rome']", "The first line should be Athens, Lima, Rome. It says: " + L[0]
assert len(L) > 1 and L[1] == "['Rome', 'Athens', 'Lima']", "The second line should still be the old order: Rome, Athens, Lima. sorted() doesn't touch the old list."
print("PASS")''',
   hint="Change one line: ordered = sorted(trip)", answer='trip = ["Rome", "Athens", "Lima"]\nordered = sorted(trip)\nprint(ordered)\nprint(trip)')),

 dict(id="copy", heading="Two names, one list",
  words=[["b = a", "Not a copy. Both names point to the same list"], ["b = a.copy()", "A real copy"], ["b = a[:]", "Also a real copy"]],
  idea="Writing b = a does not copy a list. You get a second name for the very same list. Change it through one name, and the other name sees the change too. When you want two separate lists, make a real copy with a.copy() or a[:].",
  picture="Two people share one notebook. What one writes, the other reads. A photocopy is different: now each has their own.",
  examples=[
   dict(say="One list with two names.", code='a = [3, 1, 2]\nb = a\nb.append(99)\nprint(a)', after="Nobody touched a, and still it changed."),
   dict(say="A real copy. Now they are separate.", code='a = [3, 1, 2]\nc = a.copy()\nc.append(100)\nprint(a)\nprint(c)'),
   dict(say="Numbers and text don't do this. There, the old variable keeps its value.", code='x = 5\ny = x\ny = y + 1\nprint(x)\nprint(y)')],
  mistake=dict(say="Saving the old list with = before you change it. That saves nothing.", code='today = ["milk", "bread"]\nbackup = today\ntoday.remove("milk")\nprint(backup)', fix='today = ["milk", "bread"]\nbackup = today.copy()\ntoday.remove("milk")\nprint(backup)', silent=True),
  turn=dict(task="Two teams start with the same players. Then Omar joins only team B. Fix the code so team A stays as it was.",
   starter='team_a = ["Lea", "Finn"]\nteam_b = team_a\nteam_b.append("Omar")\nprint(team_a)\nprint(team_b)\n',
   tests='''L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert L[0] == "['Lea', 'Finn']", "Team A should only be Lea and Finn. It says: " + L[0] + ". Make a real copy for team B."
assert len(L) > 1 and L[1] == "['Lea', 'Finn', 'Omar']", "Team B should be Lea, Finn and Omar. It says: " + (L[1] if len(L) > 1 else "nothing")
print("PASS")''',
   hint="Only line 2 has to change: team_b = team_a.copy()", answer='team_a = ["Lea", "Finn"]\nteam_b = team_a.copy()\nteam_b.append("Omar")\nprint(team_a)\nprint(team_b)')),
]

QUIZ = [
 dict(q="What does this print?", code='fruit = ["fig", "plum", "pear", "kiwi"]\nprint(fruit[2])', options=["fig", "plum", "pear", "kiwi"], answer=2,
      why="Places start at 0. fig is 0, plum is 1, and pear is 2."),
 dict(q="What does this print?", code='nums = [5, 3, 9]\nnums.append(1)\nprint(len(nums))', options=["3", "9", "1", "4"], answer=3,
      why="There were three items and append() added one more. len() counts items, it doesn't look at the numbers."),
 dict(q="nums is a list of numbers. What is in x after this line: x = nums.sort()?", asks="other", options=["The sorted list", "None", "An error message", "The unsorted list"], answer=1,
      why="sort() changes the list itself and hands back None. sorted(nums) would hand back a new list."),
 dict(q="What does this print?", code='letters = ["a", "b", "c", "d"]\nprint(letters[1:3])', options=["['b', 'c']", "['b', 'c', 'd']", "['a', 'b']", "['a', 'b', 'c']"], answer=0,
      why="The slice starts at place 1 and stops before place 3. That is places 1 and 2."),
 dict(q="What does this print?", code='jar = ["red", "blue", "gold"]\npick = jar.pop(0)\nprint(pick)', options=["gold", "red", "blue", "0"], answer=1,
      why="pop(0) takes out the item at place 0 and hands it over. That is red."),
 dict(q="What does this print?", code='old = [1, 2]\nnew = old\nnew.append(3)\nprint(old)', options=["[1, 2]", "[3, 1, 2]", "[1, 2, 3]", "[3]"], answer=2,
      why="new = old makes a second name for the same list. So the 3 shows up under both names."),
 dict(q="What does this print?", code='ages = [31, 8, 24]\nprint(sorted(ages, reverse=True))\nprint(ages[0])', options=["[31, 24, 8], 31", "[8, 24, 31], 8", "[24, 8, 31], 24", "[31, 24, 8], 8"], answer=0,
      why="reverse=True puts the biggest first. sorted() makes a new list, so ages still starts with 31."),
 dict(q="What happens when this runs?", code='days = ["Mon", "Tue"]\nprint(days[2])', breaks=True, options=["It prints Tue", "It prints Mon and Tue", "It prints an empty line", "It stops with an IndexError"], answer=3,
      why="Two items sit at places 0 and 1. There is no place 2, so Python stops."),
 dict(q="What does this print?", code='chores = ["dishes", "trash"]\nfor n, chore in enumerate(chores, start=1):\n    print(n, chore)', options=["0 dishes, 1 trash", "1 dishes, 2 trash", "dishes 1, trash 2", "1 dishes, 1 trash"], answer=1,
      why="start=1 makes the count begin at 1. The number comes first, because n is first in the print."),
 dict(q="You need the word soap gone from a list called cart. You don't know its place. Which line does it?", asks="other", options=['cart.remove("soap")', 'cart.pop("soap")', 'cart["soap"] = ""', 'cart.append("soap")'], answer=0,
      why="remove() looks for the item itself. pop() wants a place number, not a word."),
]

ACT = dict(
 match=dict(title="Match the list tool to its job", pairs=[["append()", "Adds an item at the end"], ["insert()", "Adds an item at the place you choose"], ["remove()", "Deletes an item you name"], ["pop()", "Takes an item out by place and hands it to you"], ["sorted()", "Gives a new list in order, the old one stays"], ["enumerate()", "Gives a number and the item in each round"]]),
 predict=dict(title="What will it print?", intro="Be the computer. Keep track of the list on paper, and type exactly what shows on the screen.", items=[
  dict(code='tools = ["saw", "file", "drill"]\nprint(tools[-1])\nprint(len(tools))', hint="-1 is always the last one. Then count the items.", why="The last item is drill, and there are three items."),
  dict(code='q = [10, 20, 30]\nq.insert(1, 15)\nq.remove(30)\nprint(q)', hint="15 goes to place 1 and pushes 20 over. Then 30 goes out.", why="After insert() it is 10, 15, 20, 30. Then 30 is taken out."),
  dict(code='temps = [12, 7, 20]\nprint(max(temps) - min(temps))\nprint(7 in temps)', hint="Biggest minus smallest. Then a yes or no question.", why="20 minus 7 is 13. The 7 is in the list, so the answer is True."),
  dict(code='words = ["sun", "ice", "rain"]\nlong = []\nfor w in words:\n    if len(w) > 3:\n        long.append(w)\nprint(long)', hint="Only words with more than 3 letters go into the new list.", why="sun and ice have exactly 3 letters. Only rain is longer."),
  dict(code='a = [1, 2]\nb = a.copy()\nb.append(9)\na[0] = 5\nprint(a)\nprint(b)', hint="A real copy makes two separate lists. Which change goes where?", why="The 9 goes only into b. The 5 goes only into a."),
 ]),
 fix=dict(title="Fix the bug", intro="Each program is broken in one place. Run it, look at what happens, and repair it.", items=[
  dict(goal="It should print the last stop of the train: Harbor", code='stops = ["Mill", "Park", "Harbor"]\nprint(stops[3])', tests='assert __out__.strip() == "Harbor", "It should print Harbor. It prints: " + __out__\nassert "[" in __src__.split("print")[-1], "Take the stop out of the list, with its place."\nprint("PASS")',
   hint="Three stops sit at places 0, 1 and 2.", solution='stops = ["Mill", "Park", "Harbor"]\nprint(stops[2])', why="The last place is one less than the count. stops[-1] works too."),
  dict(goal="It should add Lily to the guests and print all three names.", code='guests = ["Max", "Ella"]\nguests = guests.append("Lily")\nprint(guests)', tests='assert __out__.strip() != "None", "It still prints None. append() gives nothing back, so there is nothing to save."\nassert __out__.strip() == "[\'Max\', \'Ella\', \'Lily\']", "It should print Max, Ella and Lily. It prints: " + __out__\nprint("PASS")',
   hint="append() changes the list itself. What does it hand back?", solution='guests = ["Max", "Ella"]\nguests.append("Lily")\nprint(guests)', why="Without guests = in front, the changed list stays in its box."),
  dict(goal="It should print the finish times from fast to slow: [58, 61, 64]", code='times = [61, 58, 64]\nsorted(times)\nprint(times)', tests='assert __out__.strip() == "[58, 61, 64]", "It should print [58, 61, 64]. It prints: " + __out__\nassert "[61, 58, 64]" in __src__, "Leave the first line as it is, and let Python put the times in order."\nprint("PASS")',
   hint="sorted() makes a new list. Is anyone keeping it?", solution='times = [61, 58, 64]\ntimes = sorted(times)\nprint(times)', why="Now the new list goes back into times. times.sort() would do it as well."),
  dict(goal="It should make a new list with every price plus 1 dollar: [5, 8, 3]", code='prices = [4, 7, 2]\nfor p in prices:\n    raised = []\n    raised.append(p + 1)\nprint(raised)', tests='assert __out__.strip() != "[3]", "Only the last price is left. Look at the line that makes the empty list. How often does it run?"\nassert __out__.strip() == "[5, 8, 3]", "It should print [5, 8, 3]. It prints: " + __out__\nassert "for " in __src__, "Keep the loop and repair it."\nprint("PASS")',
   hint="The list gets emptied in every round. Where should it be made?", solution='prices = [4, 7, 2]\nraised = []\nfor p in prices:\n    raised.append(p + 1)\nprint(raised)', why="Make the empty list once, above the loop. Then every round adds to it."),
 ]))

STORY = dict(title="The mountain rescue list",
 setup=["It's Sunday afternoon and fog rolls in over the ski area. Tomas runs the rescue hut. Skiers who are lost or hurt call in, and the team picks them up one by one.",
        "The names used to go on a whiteboard. Last weekend somebody wiped off a name by accident, and a skier waited two hours in the cold.",
        "Now the names go into a Python list on the hut computer. You are on the keyboard, and Tomas has the radio."],
 needs="What the hut needs",
 picture=dict(src="img/pic/py-5-story.webp", alt="A small red rescue hut on a foggy mountain, with a snowmobile, a sled and skis standing in the snow"),
 steps=[
  dict(happened="Three people are waiting: Ida, Marc and Sun. The radio crackles, and a fourth skier called Petra reports a twisted knee. New calls go to the end of the line.",
   see=["waiting holds Ida, Marc and Sun, in that order", "Nobody may lose their place"], need="Petra has to be last in the line, and the others stay where they are.",
   ask="Which line adds Petra the right way?", codeopts=True,
   options=[dict(t='waiting.insert(0, "Petra")', why="Place 0 is the front. Petra would jump ahead of three people who called first."),
            dict(t='waiting.append("Petra")', why="append() puts the new name at the end. Ida, Marc and Sun keep their places."),
            dict(t='waiting[-1] = "Petra"', why="This swaps out the last item. Sun would be gone from the list, just like on the whiteboard.")],
   answer=1, check=dict(code='waiting = ["Ida", "Marc", "Sun"]\n@@\nprint(waiting)', tests='assert __out__=="[\'Ida\', \'Marc\', \'Sun\', \'Petra\']"\nprint("PASS")')),
  dict(happened="The snowmobile is ready. It picks up whoever called first. Tomas needs that name for the radio, and it should come off the list in the same step.",
   see=["Ida called first", "If the name stays on the list, the team drives out twice"], need="The first name in a variable, and gone from the list.",
   ask="Which line does both?", codeopts=True,
   options=[dict(t="now = waiting[0]", why="You get Ida's name, but it stays on the list. The team would drive out to Ida again."),
            dict(t="now = waiting.pop()", why="With empty brackets, pop() takes the last one. Petra would go first, and Ida waits even longer."),
            dict(t="now = waiting.pop(0)", why="It takes out the item at place 0 and hands it to you. Tomas gets the name, and the list is right.")],
   answer=2, check=dict(code='waiting = ["Ida", "Marc", "Sun", "Petra"]\n@@\nprint(now, waiting)', tests='assert __out__=="Ida [\'Marc\', \'Sun\', \'Petra\']"\nprint("PASS")')),
  dict(happened="Next, Tomas wants numbers in front of the names, so everybody on the radio knows who comes next. The program prints them, but the crew is confused.",
   see=["The crew asks: who is number 0?", "The names are in the right order"], need="Marc should be number 1, not number 0.",
   code='waiting = ["Marc", "Sun", "Petra"]\nfor number, name in enumerate(waiting):\n    print(number, name)',
   ask="What should you change?",
   options=[dict(t="Add start=1 inside the brackets of enumerate", why="Yes. enumerate() counts from 0 unless you tell it where to begin. The names stay as they are."),
            dict(t="Put an extra name at the front of the waiting list", why="Then a made up skier would be number 0. The team would look for somebody who isn't there."),
            dict(t="Swap the words number and name in the for line", why="Then number would hold the skier and name would hold the count. The 0 would still be there.")],
   answer=0),
  dict(happened="Before the next trip, Tomas wants a copy of the list for the hospital. You save it as backup. Then Marc comes in on foot, and you take the name off the waiting list. The hospital calls: where is Marc?",
   see=["The hospital list has only Sun and Petra", "Marc was taken off waiting, not off backup"], need="The backup has to keep every name, whatever happens to the waiting list.",
   code='waiting = ["Marc", "Sun", "Petra"]\nbackup = waiting\nwaiting.remove("Marc")\nprint(backup)',
   ask="Why is Marc missing from the backup?",
   options=[dict(t="remove() always takes the name out of every list there is", why="remove() only touches the list in front of the dot. With two separate lists, the backup would be safe."),
            dict(t="The backup was printed too late, after the name was gone", why="A real copy could be printed at any time. Printing later doesn't change what is in a separate list."),
            dict(t="backup is not a copy, just a second name for the same list", why="Right. With waiting.copy() there are two lists, and the hospital keeps all three names.")],
   answer=2),
  dict(happened="It's getting dark. The hut has the minutes that each trip took. Tomas wants to report the two longest ones, longest first. But the old order must stay, because it goes into the logbook.",
   see=["trips holds 25, 40, 15 and 55", "The logbook needs them in the order they happened"], need="The two biggest numbers, and trips stays unchanged.",
   ask="Which line gives Tomas the two longest trips?", codeopts=True,
   options=[dict(t="longest = sorted(trips, reverse=True)[:2]", why="sorted() makes a new list with the biggest first, and [:2] keeps two of them. trips stays as it was."),
            dict(t="longest = trips.sort(reverse=True)[:2]", why="sort() changes the list itself and gives back None. You can't cut a piece out of None, so Python stops."),
            dict(t="longest = sorted(trips, reverse=True)[1:2]", why="Places start at 0, so this skips the longest trip. And it stops before place 2, so only one trip is left.")],
   answer=0, check=dict(code='trips = [25, 40, 15, 55]\n@@\nprint(longest, trips)', tests='assert __out__=="[55, 40] [25, 40, 15, 55]"\nprint("PASS")')),
 ],
 end="At six the list is empty. Everybody is in the hut with tea and a blanket. Tomas wipes the old whiteboard clean and writes on it: cocoa is ready.")

EXERCISE = dict(title="Winter wishlist cleaner",
 intro="People type wishes in a hurry, with odd spaces, capitals and the same thing twice. Write a program that takes one line of wishes with commas between them and prints a clean list.",
 steps=["Ask for the wishes on one line. Cut the line at the commas with split().", "Loop over the parts. Clean each one with strip() and lower().", "Skip empty ones, and skip a wish that is already in your clean list. Append the rest.",
        "Print how many wishes there are, like this: 3 wishes", "Print them from A to Z, with numbers from 1. The first line could be: 1. boots"],
 instructions="Ask for a line of wishes, clean them up, and print them sorted with numbers.",
 starter='# 1: ask for one line, and cut it at the commas\n\n# 2: start with an empty clean list\n\n# 3: loop: clean each wish, skip empty ones and doubles, append the rest\n\n# 4: print how many wishes there are\n\n# 5: print them sorted, with numbers from 1\n',
 stdin="Sled, boots ,SLED,, new hat",
 solution='line = input("Wishes, with commas? ")\nwishes = line.split(",")\nclean = []\nfor raw in wishes:\n    wish = raw.strip().lower()\n    if wish != "" and wish not in clean:\n        clean.append(wish)\nprint(len(clean), "wishes")\nfor number, wish in enumerate(sorted(clean), start=1):\n    print(f"{number}. {wish}")\n',
 hints=["Clean first and check after: wish = raw.strip().lower()", 'The question has two parts: if wish != "" and wish not in clean:', 'For the last part: for number, wish in enumerate(sorted(clean), start=1): and then an f-string with a dot.'],
 tests='''def go(t):
    L = [x.strip() for x in __run__([t]).split("\\n")]
    k = [i for i, x in enumerate(L) if x.endswith("wishes")]
    assert k, "There should be a line with the number of wishes, like: 3 wishes"
    return [L[k[-1]].split()[-2]] + L[k[-1] + 1:]
one = go("Sled, boots ,SLED,, new hat")
assert one[0] != "5", "It counts 5 wishes. Skip the empty one, and skip the second sled."
assert one[0] != "4", "It counts 4 wishes. Either the empty one or the second sled is still in there."
assert one[0] == "3", "There should be 3 wishes: boots, new hat and sled. It counts " + one[0] + "."
assert one[1:] == ["1. boots", "2. new hat", "3. sled"], "After the count it should print 1. boots, then 2. new hat, then 3. sled. It prints: " + ", ".join(one[1:])
two = go("zebra socks,Apple pie , APPLE PIE")
assert two == ["2", "1. apple pie", "2. zebra socks"], "For zebra socks, Apple pie, APPLE PIE there should be 2 wishes, with apple pie first."
print("PASS")''')
