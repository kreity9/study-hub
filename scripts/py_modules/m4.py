# Module 4. Outputs and error messages are NOT typed here: make_py.py runs every program and fills them in.
MINUTES = 60
GOALS = ["Repeat lines with a for loop", "Count with range(), forwards, backwards and in jumps", "Add things up inside a loop", "Repeat with while, and stop a loop that runs forever",
         "Leave a loop with break, skip a round with continue, and put one loop inside another"]
PICTURE = dict(src="img/pic/py-4.webp", alt="A ski chairlift with a row of chairs going up a snowy hill on a cable, past pine trees",
  text="A chairlift is a loop. The same chair goes around again and again, and each round it carries someone new.")

LESSON = [
 dict(id="for", heading="A for loop repeats for you",
  words=[["loop", "Code that runs more than once"], ["for ... in ...:", "Takes one item at a time and runs the block for it"]],
  idea="A for loop takes a group of things and goes through it one item at a time. For each item it runs the block below, the lines pushed in by 4 spaces. The name after for is the loop variable. It holds the item whose turn it is. A string is a group of letters, so you can loop over it.",
  picture="It's like dealing with a line of people at a counter. You help one, then the next, until nobody is left.",
  examples=[
   dict(say="One letter at a time. The variable letter changes every round.", code='for letter in "ice":\n    print(letter)'),
   dict(say="The block can have more than one line. The last line isn't pushed in, so it runs once.", code='for letter in "hot":\n    print("Next letter:")\n    print(letter.upper())\nprint("All done")'),
   dict(say="An if can sit inside the loop. Its lines get 4 more spaces.", code='for letter in "sled dog":\n    if letter == "d":\n        print("found a d")'),
   dict(say="You pick the name of the loop variable. Choose one that says what it holds.", code='phone = "555"\nfor digit in phone:\n    print("Press", digit)', after="Soon you'll loop over whole lists of things. That comes in Module 5.")],
  mistake=dict(say="Forgetting to push the block in. Python doesn't know what to repeat.", code='for letter in "ice":\nprint(letter)', fix='for letter in "ice":\n    print(letter)'),
  turn=dict(task="Print the word winter one letter per line, and make every letter a capital.",
   starter='word = "winter"\n# loop over word, and print each letter as a capital\n',
   tests='''assert __out__.strip() != "", "Nothing printed yet. Start with for letter in word:"
L = __out__.split("\\n")
assert len(L) == 6, "There should be 6 lines, one for each letter. There are " + str(len(L)) + "."
assert __out__.split() == ["W", "I", "N", "T", "E", "R"], "The letters should be capitals. The first line says: " + L[0]
assert "for " in __src__, "Right letters. Now let a for loop do the repeating."
print("PASS")''',
   hint="In the block, print letter.upper().", answer='word = "winter"\nfor letter in word:\n    print(letter.upper())')),

 dict(id="range", heading="Counting with range()",
  words=[["range(5)", "The numbers 0, 1, 2, 3, 4"], ["range(1, 5)", "The numbers 1, 2, 3, 4"]],
  idea="To repeat something a set number of times, use range(). With one number, range(5) starts at 0 and gives five numbers: 0 to 4. With two numbers you choose the start and the stop. The stop number is never included. That surprises almost everybody at first.",
  picture="It works like a slice from Module 2. The second number is where you stop, not the last one you get.",
  fig=dict(boxes=[dict(name="1", value="yes", note="the start"), dict(name="2", value="yes"), dict(name="3", value="yes"), dict(name="4", value="no", note="the stop")], caption="range(1, 4) gives 1, 2 and 3."),
  examples=[
   dict(say="Three rounds. The count starts at 0.", code='for i in range(3):\n    print(i)'),
   dict(say="Pick your own start. The 4 is left out.", code='for i in range(1, 4):\n    print(i)'),
   dict(say="Just repeat. You don't have to use the number at all.", code='for i in range(3):\n    print("Ho!")'),
   dict(say="The stop can come from a variable. Add 1 so the last number gets its turn.", code='floors = int(input("How many floors? "))\nfor floor in range(1, floors + 1):\n    print("Floor", floor)', stdin="4")],
  mistake=dict(say="Thinking the stop number is included. This should count to 5, but it ends at 4.", code='for day in range(1, 5):\n    print("Day", day)', fix='for day in range(1, 6):\n    print("Day", day)', silent=True),
  turn=dict(task="A skater does 5 laps. Print Lap 1, Lap 2 and so on, up to Lap 5.",
   starter='# loop with range() and print Lap and the number\n',
   tests='''L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert L, "Nothing printed yet. Start with for lap in range("
assert L[0] != "Lap 0", "It starts at Lap 0. Give range two numbers so it starts at 1."
assert L[-1] != "Lap 4", "It ends at Lap 4. The stop number is left out, so make it one higher."
assert L == ["Lap 1", "Lap 2", "Lap 3", "Lap 4", "Lap 5"], "It should print Lap 1 to Lap 5. The first line says: " + L[0] + ". The last one says: " + L[-1]
assert "range(" in __src__, "Right lines. Now let range() count for you."
print("PASS")''',
   hint="range(1, 6) gives 1, 2, 3, 4 and 5.", answer='for lap in range(1, 6):\n    print("Lap", lap)')),

 dict(id="step", heading="Jumping and counting down",
  words=[["range(0, 10, 5)", "Start, stop, and how far to jump"], ["step", "The size of each jump"]],
  idea="Give range() a third number and it jumps by that much. This is called the step. So range(0, 10, 5) gives 0 and 5. A minus step counts down. The stop is still left out, whichever way you go.",
  picture="It's like taking the stairs two at a time. Same stairs, fewer steps.",
  examples=[
   dict(say="Jump by 5. The 10 is the stop, so it doesn't show.", code='for i in range(0, 10, 5):\n    print(i)'),
   dict(say="Every second house number.", code='for house in range(1, 10, 2):\n    print("House", house)'),
   dict(say="Count down with a minus step. To see the 1, stop at 0.", code='for n in range(3, 0, -1):\n    print(n)\nprint("Go!")')],
  mistake=dict(say="Counting down without a minus step. Python can't get from 3 to 0 by going up, so the loop runs zero times. There's no error.", code='for n in range(3, 0):\n    print(n)\nprint("Go!")', fix='for n in range(3, 0, -1):\n    print(n)\nprint("Go!")', silent=True),
  turn=dict(task="A theater row uses only even seat numbers. Print the seats from 10 to 20, and include the 20.",
   starter='# print 10, 12, 14, 16, 18, 20 with one loop\n',
   tests='''L = __out__.split()
assert L, "Nothing printed yet. Use range( with three numbers."
assert L[-1] != "18", "The 20 is missing. The stop is left out, so it has to be bigger than 20."
assert L == ["10", "12", "14", "16", "18", "20"], "It should print 10, 12, 14, 16, 18 and 20. It prints: " + " ".join(L)
assert "range(" in __src__, "Right numbers. Now get them from range()."
print("PASS")''',
   hint="Start at 10, jump by 2, and stop at 21 so that 20 still counts.", answer='for seat in range(10, 21, 2):\n    print(seat)')),

 dict(id="total", heading="Adding things up in a loop",
  words=[["accumulator", "A variable that builds up a total, round by round"], ["total = total + x", "Take the old total, add x, save it again"]],
  idea="Want a total? Make a variable before the loop and set it to 0. Inside the loop, add the new number to it. After the last round it holds the whole sum. The name for this trick is accumulator. Make it before the loop, because inside the loop it would go back to 0 every round.",
  picture="It's a jar on the counter. You start with it empty and drop coins in. You don't empty it between coins.",
  examples=[
   dict(say="Add 1, 2, 3 and 4. Look at the total after each round.", code='total = 0\nfor n in range(1, 5):\n    total = total + n\n    print("added", n, "total is", total)\nprint("The end:", total)'),
   dict(say="Add up what someone types. The question comes back each round.", code='total = 0\nfor day in range(3):\n    inches = int(input("Inches of snow? "))\n    total = total + inches\nprint("Total inches:", total)', stdin="2\n5\n7"),
   dict(say="Counting is the same trick. Add 1 each time you find something.", code='count = 0\nfor letter in "snow boots":\n    if letter == "o":\n        count = count + 1\nprint("Letter o:", count)'),
   dict(say="A shorter way to write it. += means add this to what is there.", code='total = 0\nfor n in range(3):\n    total += 10\nprint(total)')],
  mistake=dict(say="Making the total inside the loop. It goes back to 0 every round, so only the last number is left.", code='for n in range(1, 5):\n    total = 0\n    total = total + n\nprint(total)', fix='total = 0\nfor n in range(1, 5):\n    total = total + n\nprint(total)', silent=True),
  turn=dict(task="Ask for the price of 3 things, one after the other. Print the sum at the end.",
   starter='total = 0\n# ask 3 times for a price, and add each one to total\n\nprint(total)\n', stdin="4\n10\n6",
   tests='''def last(*a): return __run__(list(a)).split("\\n")[-1].split("? ")[-1].strip()
assert last("4", "10", "6") != "0", "The total is still 0. Ask for the price inside the loop, and add it to total."
assert last("4", "10", "6") != "6", "It prints only the last price. Add to the old total: total = total + price"
assert float(last("4", "10", "6")) == 20, "4, 10 and 6 make 20. It prints: " + last("4", "10", "6")
assert float(last("1", "1", "5")) == 7, "For 1, 1 and 5 it should print 7. It prints: " + last("1", "1", "5")
assert "for " in __src__ or "while " in __src__, "Right sum. Now write the question once and let a loop repeat it."
print("PASS")''',
   hint='Inside the loop: price = float(input("Price? ")) and then total = total + price', answer='total = 0\nfor i in range(3):\n    price = float(input("Price? "))\n    total = total + price\nprint(total)')),

 dict(id="while", heading="while: keep going as long as it's True",
  words=[["while ...:", "Repeats the block as long as the answer is True"]],
  idea="A for loop knows how many rounds it will do. A while loop doesn't. It asks a question before every round, just like an if. When the answer is True, it runs the block and asks again. When it's False, the loop is over and Python moves on.",
  picture="Shovel while there is snow on the path. You don't count the scoops. You look up and check.",
  examples=[
   dict(say="A countdown. The last line of the block makes count smaller.", code='count = 3\nwhile count > 0:\n    print(count)\n    count = count - 1\nprint("Liftoff!")'),
   dict(say="Ask again until the answer is right.", code='word = input("Password? ")\nwhile word != "pine":\n    print("Nope")\n    word = input("Password? ")\nprint("Welcome")', stdin="oak\nfir\npine"),
   dict(say="How many weeks until the savings reach 100?", code='savings = 40\nweeks = 0\nwhile savings < 100:\n    savings = savings + 25\n    weeks = weeks + 1\nprint(weeks, "weeks,", savings, "dollars")'),
   dict(say="If the answer is False right away, the block never runs.", code='count = 0\nwhile count > 0:\n    print(count)\nprint("Nothing to count")')],
  mistake=dict(say="Using if when you want to repeat. An if asks one time only.", code='count = 3\nif count > 0:\n    print(count)\n    count = count - 1\nprint("Liftoff!")', fix='count = 3\nwhile count > 0:\n    print(count)\n    count = count - 1\nprint("Liftoff!")', silent=True),
  turn=dict(task="You have 50 dollars and a museum ticket costs 12. Keep buying while you can pay for one more. After each ticket, print the money that is left.",
   starter='money = 50\n# while there is enough for a ticket: pay 12, then print what is left\n',
   tests='''L = __out__.split()
assert L, "Nothing printed yet. Start with while money >= 12:"
assert L[0] != "50", "It prints before you pay. Take away 12 first, then print."
assert not L[-1].startswith("-"), "The money went below zero. Only go on while money is at least 12."
assert L == ["38", "26", "14", "2"], "It should print 38, 26, 14 and 2. It prints: " + " ".join(L[:8])
assert "while " in __src__, "Right numbers. Now use a while loop, since you don't know the number of tickets."
print("PASS")''',
   hint="The question is money >= 12. In the block: money = money - 12, then print(money).", answer='money = 50\nwhile money >= 12:\n    money = money - 12\n    print(money)')),

 dict(id="forever", heading="When a loop never stops",
  words=[["infinite loop", "A loop whose question never turns False"]],
  idea="Something inside a while loop has to change the answer to its question. If nothing does, the loop runs forever. That is an infinite loop. It happens to everyone. On this page the program gets stopped for you. On your own computer, press Ctrl and C together. In VS Code you can also click the trash can on the terminal.",
  picture="It's a merry-go-round with no off switch. Somebody has to pull the plug.",
  examples=[
   dict(say="The safe version: print, then change the number.", code='cups = 1\nwhile cups <= 3:\n    print("Cup", cups)\n    cups = cups + 1'),
   dict(say="Not sure what a loop is doing? Print the variable each round and watch it.", code='water = 10\nwhile water > 3:\n    print("before:", water)\n    water = water - 4\nprint("after the loop:", water)'),
   dict(say="A smaller sign saves you here. The number jumps over 0, and < still catches it. With != 0 it would never stop.", code='left = 5\nwhile left > 0:\n    left = left - 2\nprint("stopped at", left)')],
  mistake=dict(say="Forgetting to change the variable. cups stays 1, so the question is always True.", code='cups = 1\nwhile cups <= 3:\n    print("Cup", cups)', fix='cups = 1\nwhile cups <= 3:\n    print("Cup", cups)\n    cups = cups + 1'),
  turn=dict(task="A phone charges 10 percent at a time. It should print 70, 80 and 90, and then Full. Right now it never stops. Add the missing line.",
   starter='charge = 70\nwhile charge < 100:\n    print(charge)\nprint("Full")\n',
   tests='''L = __out__.split()
assert L[:2] != ["70", "70"], "It still prints 70 over and over. Something in the block has to make charge bigger."
assert L == ["70", "80", "90", "Full"], "It should print 70, 80, 90 and Full. It prints: " + " ".join(L[:8])
assert "while " in __src__, "Keep the while loop and repair it."
print("PASS")''',
   hint="Push the new line in by 4 spaces, under the print: charge = charge + 10", answer='charge = 70\nwhile charge < 100:\n    print(charge)\n    charge = charge + 10\nprint("Full")')),

 dict(id="break", heading="Leave early, or skip one round",
  words=[["break", "Leaves the loop right away"], ["continue", "Skips the rest of this round and goes to the next one"]],
  idea="Two words give you more control over a loop. The word break ends the whole loop, right now. The word continue ends only this round, and the loop goes on with the next item. Both usually sit inside an if, because you only want them sometimes.",
  picture="Reading a stack of mail: junk goes aside and you take the next letter. That's continue. When you find the one you need, you stop reading. That's break.",
  examples=[
   dict(say="Day 3 is skipped. At day 5 the loop is over.", code='for day in range(1, 8):\n    if day == 3:\n        continue\n    if day == 5:\n        break\n    print("Day", day)'),
   dict(say="Stop at the first space. That gives you the first word.", code='for letter in "red hat":\n    if letter == " ":\n        break\n    print(letter)'),
   dict(say="while True runs forever on purpose, until a break ends it.", code='while True:\n    answer = input("Are we there yet? ")\n    if answer == "yes":\n        break\n    print("Keep driving")\nprint("We made it")', stdin="no\nno\nyes")],
  mistake=dict(say="Using break when you only want to skip one. Days 4 and 5 are gone too.", code='for day in range(1, 6):\n    if day == 3:\n        break\n    print("Day", day)', fix='for day in range(1, 6):\n    if day == 3:\n        continue\n    print("Day", day)', silent=True),
  turn=dict(task="An elevator has buttons 1 to 10. Leave out button 4, and stop before button 8. So print 1, 2, 3, 5, 6 and 7.",
   starter='for button in range(1, 11):\n    # skip 4\n    # leave the loop at 8\n    print(button)\n',
   tests='''L = __out__.split()
assert "4" not in L, "Button 4 still prints. Use continue when button is 4, above the print."
assert "8" not in L, "Button 8 still prints. Use break when button is 8, above the print."
assert L == ["1", "2", "3", "5", "6", "7"], "It should print 1, 2, 3, 5, 6 and 7. It prints: " + " ".join(L)
assert "continue" in __src__ and "break" in __src__, "Right numbers. Now get them with continue and break."
print("PASS")''',
   hint="Two ifs above the print. The first holds continue, the second holds break.", answer='for button in range(1, 11):\n    if button == 4:\n        continue\n    if button == 8:\n        break\n    print(button)')),

 dict(id="nested", heading="A loop inside a loop",
  words=[["outer loop", "The first one, at the left edge"], ["inner loop", "The one pushed in below it"]],
  idea="A loop can sit inside another loop. For every single round of the outer loop, the inner loop runs from start to end. So 3 outer rounds with 2 inner rounds make 6 rounds in all. The lines of the inner loop are pushed in by 8 spaces.",
  picture="Think of a clock. The minute hand goes all the way around before the hour hand moves one step.",
  examples=[
   dict(say="Watch the right number run through before the left one moves.", code='for row in range(1, 4):\n    for col in range(1, 3):\n        print(row, col)'),
   dict(say="A line at 4 spaces belongs to the outer loop only.", code='for floor in range(1, 3):\n    print("Floor", floor)\n    for room in range(1, 4):\n        print("  room", room)'),
   dict(say="Count all the rounds.", code='rounds = 0\nfor a in range(4):\n    for b in range(5):\n        rounds = rounds + 1\nprint(rounds)')],
  mistake=dict(say="Using the same name in both loops. The inner loop overwrites the number of the outer one.", code='for n in range(1, 3):\n    for n in range(5, 7):\n        print("row", n)', fix='for row in range(1, 3):\n    for seat in range(5, 7):\n        print("row", row, "seat", seat)', silent=True),
  turn=dict(task="A game has 3 levels, and every level has 2 bosses. Print a line for each one: Level 1 Boss 1, then Level 1 Boss 2, and so on.",
   starter='for level in range(1, 4):\n    # add an inner loop for boss 1 and boss 2\n    print("Level", level)\n',
   tests='''L = [x.strip() for x in __out__.split("\\n") if x.strip()]
assert len(L) >= 6, "There should be 6 lines, 3 levels times 2 bosses. There are " + str(len(L)) + "."
assert L[0] == "Level 1 Boss 1", "The first line should be Level 1 Boss 1. It says: " + L[0]
assert L[1] == "Level 1 Boss 2", "The second line should be Level 1 Boss 2. It says: " + L[1]
assert len(L) == 6 and L[-1] == "Level 3 Boss 2", "It should end with Level 3 Boss 2 after 6 lines. There are " + str(len(L)) + " lines, and the last one says: " + L[-1]
print("PASS")''',
   hint='Under the outer loop: for boss in range(1, 3): and push the print in by 8 spaces.', answer='for level in range(1, 4):\n    for boss in range(1, 3):\n        print("Level", level, "Boss", boss)')),
]

QUIZ = [
 dict(q="What does this print?", code='for i in range(3):\n    print(i)', options=["0, 1, 2", "1, 2, 3", "0, 1, 2, 3", "1, 2"], answer=0,
      why="One number means start at 0. The 3 is the stop, and the stop is left out."),
 dict(q="What does this print?", code='points = 0\nfor n in range(1, 5):\n    points = points + n\nprint(points)', options=["4", "6", "10", "1234"], answer=2,
      why="It adds 1, 2, 3 and 4. That makes 10. The print is outside the loop, so you see it once."),
 dict(q="What does break do inside a loop?", asks="other", options=["Skips to the next round", "Pauses the whole program", "Starts the loop over again", "Leaves the loop right away"], answer=3,
      why="break ends the loop on the spot. Skipping to the next round is what continue does."),
 dict(q="A while loop never stops. What is the most likely reason?", asks="other", options=["The program has too many variables", "The question never becomes False", "The loop uses range() to count", "The loop has a print line in it"], answer=1,
      why="A while loop goes on as long as its question is True. Something inside has to change the answer."),
 dict(q="What does this print?", code='for bus in range(10, 20, 5):\n    print(bus)', options=["10, 15, 20", "10, 20", "15, 20", "10, 15"], answer=3,
      why="It starts at 10 and jumps by 5. The 20 is the stop, so it's left out."),
 dict(q="What does this print?", code='fish = 3\nwhile fish < 3:\n    print("fish")\nprint("done")', options=["fish, done", "done", "fish", "fish, fish, fish, done"], answer=1,
      why="3 is not less than 3, so the question is False at the start. The block never runs."),
 dict(q="What does this print?", code='found = 0\nfor letter in "banana":\n    if letter == "a":\n        found = found + 1\nprint(found)', options=["1", "6", "3", "aaa"], answer=2,
      why="The word has three a's. Each one adds 1 to found."),
 dict(q="What does this print?", code='boxes = 0\nfor shelf in range(2):\n    for spot in range(3):\n        boxes = boxes + 1\nprint(boxes)', options=["6", "5", "3", "2"], answer=0,
      why="The inner loop does 3 rounds for each of the 2 outer rounds. 2 times 3 is 6."),
 dict(q="What does this print?", code='for n in range(1, 5):\n    if n == 2:\n        continue\n    print(n)', options=["1", "1, 3, 4", "3, 4", "1, 2, 3, 4"], answer=1,
      why="continue skips only the round with 2. The loop goes on with 3 and 4."),
 dict(q="You want to ask for a PIN again and again until it's right. Which loop fits?", asks="other", options=["A for loop over the digits of the PIN", "A for loop with range(10) around it", "A while loop that runs until it matches", "An if with an else around the question"], answer=2,
      why="Nobody knows how many tries it takes. A while loop keeps going until the answer changes."),
]

ACT = dict(
 match=dict(title="Match the loop word to its job", pairs=[["for loop", "Goes through items one at a time"], ["while loop", "Repeats as long as its question is True"], ["range()", "Makes numbers, and leaves out the stop"], ["break", "Ends the whole loop at once"], ["continue", "Drops this round and starts the next"], ["accumulator", "A variable that builds up a total"]]),
 predict=dict(title="What will it print?", intro="Be the computer. Go round by round, and type exactly what shows on the screen.", items=[
  dict(code='for i in range(4):\n    print(i * 2)', hint="i is 0, then 1, then 2, then 3. Double each one.", why="Four rounds that start at 0, so the doubles are 0, 2, 4 and 6."),
  dict(code='for mile in range(2, 9, 3):\n    print(mile)', hint="Start at 2 and jump by 3. Stop before 9.", why="2, then 5, then 8. The next one would be 11, and that's past the stop."),
  dict(code='n = 10\nwhile n > 1:\n    n = n // 2\n    print(n)', hint="Cut n in half each round, and drop anything after the point. When is n not bigger than 1?", why="10 becomes 5, then 2, then 1. Now 1 is not bigger than 1, so the loop ends."),
  dict(code='for n in range(1, 7):\n    if n % 2 == 0:\n        continue\n    if n == 5:\n        break\n    print(n)\nprint("out")', hint="Even numbers get skipped. What happens at 5?", why="1 and 3 print. 2 and 4 are skipped, and at 5 the loop is over before the print."),
  dict(code='line = ""\nfor letter in "tap":\n    line = letter + line\nprint(line)', hint="Each new letter goes in front of what is already there.", why="First t, then at, then pat. Putting each letter in front turns the word around."),
 ]),
 fix=dict(title="Fix the bug", intro="Each program is broken in one place. Run it, look at what happens, and repair it.", items=[
  dict(goal="It should light candles 1 to 6, one per line. The last line should be: Candle 6", code='for candle in range(1, 6):\n    print("Candle", candle)', tests='L = __out__.split("\\n")\nassert L[0] == "Candle 1", "The first line should be Candle 1. It says: " + L[0]\nassert L[-1] == "Candle 6", "The last line should be Candle 6. It says: " + L[-1]\nprint("PASS")',
   hint="The stop number is never included. What should it be?", solution='for candle in range(1, 7):\n    print("Candle", candle)', why="With 7 as the stop, 6 is the last number you get."),
  dict(goal="It should count an elevator down: 3, 2, 1, and then Lobby.", code='level = 3\nwhile level > 0:\n    print(level)\nprint("Lobby")', tests='assert __out__.split() == ["3", "2", "1", "Lobby"], "It should print 3, 2, 1, Lobby. It starts with: " + " ".join(__out__.split()[:5])\nprint("PASS")',
   hint="Does anything in the block ever change level?", solution='level = 3\nwhile level > 0:\n    print(level)\n    level = level - 1\nprint("Lobby")', why="Now level gets smaller every round, so the question turns False at 0."),
  dict(goal="It should add up the eggs from 4 hens, where each hen lays 2. The answer is 8.", code='for hen in range(4):\n    eggs = eggs + 2\nprint(eggs)', tests='assert __out__.strip() == "8", "It should print 8 one time. It prints: " + __out__\nassert "for " in __src__, "Keep the loop and repair it."\nprint("PASS")',
   hint="Python has never heard of eggs in round one. What should it start with, and where?", solution='eggs = 0\nfor hen in range(4):\n    eggs = eggs + 2\nprint(eggs)', why="eggs has to exist before the loop, and it starts at 0."),
  dict(goal="It should fill a jar one marble at a time, from 1 to 5, and then say Jar is full.", code='marbles = 0\nwhile marbles > 5:\n    marbles = marbles + 1\n    print(marbles)\nprint("Jar is full")', tests='assert __out__.split("\\n")[:-1] == ["1", "2", "3", "4", "5"], "Above the last line it should print 1 to 5. It prints: " + " ".join(__out__.split("\\n")[:-1][:8])\nprint("PASS")',
   hint="The loop never starts. Is 0 bigger than 5?", solution='marbles = 0\nwhile marbles < 5:\n    marbles = marbles + 1\n    print(marbles)\nprint("Jar is full")', why="While there are fewer than 5 marbles, the loop goes on."),
 ]))

STORY = dict(title="The snow plow night",
 setup=["It's 3 in the morning and 9 inches of snow have fallen. Lena runs the plow garage for a small mountain town. The school bus leaves at 7.",
        "Lena sends out the trucks by radio. Every street has to be on a printed list, or somebody forgets it.",
        "Writing the list by hand takes an hour that nobody has tonight. You sit next to Lena with a laptop, and you both turn the plan into Python loops."],
 needs="What the garage needs",
 picture=dict(src="img/pic/py-4-story.webp", alt="A town garage at night in the snow, with an orange plow truck in front and street lamps along a white road"),
 steps=[
  dict(happened="The town has 12 streets. They are called Street 1 to Street 12. Lena wants one line on the list for each of them.",
   see=["The first sign in town says Street 1", "The bus turns around on Street 12, so that one can't be missing"], need="Twelve lines, from Street 1 to Street 12.",
   ask="Which line should start the loop?", codeopts=True,
   options=[dict(t="for street in range(1, 13):", why="It starts at 1 and stops before 13. So 12 is the last street on the list."),
            dict(t="for street in range(1, 12):", why="The stop is left out, so the list ends at Street 11. The bus would get stuck on Street 12."),
            dict(t="for street in range(0, 12):", why="That gives twelve lines, but they go from 0 to 11. There is no Street 0, and Street 12 is missing.")],
   answer=0, check=dict(code='@@\n    print("Street", street)', tests='L=__out__.split("\\n")\nassert len(L)==12 and L[0]=="Street 1" and L[-1]=="Street 12"\nprint("PASS")')),
  dict(happened="Next is the salt. Truck 1 takes 100 bags, truck 2 takes 200 and truck 3 takes 300. Lena wants the sum, so she can order more before breakfast. The program says 300.",
   see=["There are three trucks", "100, 200 and 300 make 600"], need="The bags of all three trucks together.",
   code='for truck in range(1, 4):\n    bags = 0\n    bags = bags + truck * 100\nprint("Bags used:", bags)',
   ask="Why is the sum too small?",
   options=[dict(t="The range stops too early, so truck 3 is never counted", why="range(1, 4) gives 1, 2 and 3. The 300 on the screen is truck 3, so that one is there."),
            dict(t="The print comes after the loop, so it runs too late", why="After the loop is the right place for a sum. Inside the loop it would print three times."),
            dict(t="The bags go back to 0 in every round of the loop", why="Yes. The line bags = 0 belongs above the loop. Then each truck adds to what is already there.")],
   answer=2),
  dict(happened="Truck 2 has 50 gallons of fuel and burns 15 on each big street. Lena wants to see how the fuel goes down before the truck must come back. The program prints the same line over and over.",
   see=["The screen fills with Fuel: 50", "The truck may go on as long as it has 15 gallons or more"], need="A list that goes down and then ends.",
   code='fuel = 50\nwhile fuel >= 15:\n    print("Fuel:", fuel)\nprint("Come back")', breaks=True,
   ask="What is missing?",
   options=[dict(t="A break right below the print line, so it stops there", why="Then you'd see one line, Fuel: 50, and the loop would be over. Lena wants to see the fuel go down."),
            dict(t="A line in the block that takes 15 away from the fuel", why="Right. With fuel = fuel - 15 the list says 50, 35, 20. Then only 5 is left and the loop ends."),
            dict(t="A bigger number in the question, like fuel >= 50", why="The fuel would still be 50 in every round. As long as nothing changes it, the answer stays True.")],
   answer=1),
  dict(happened="A tree has fallen across Street 7. Lena radios: leave out 7 for now, and do the others. But the new list stops after Street 6.",
   see=["The list shows Street 5 and Street 6, then nothing", "Streets 8 and 9 are clear and waiting"], need="Every street from 5 to 9, but not 7.",
   code='for street in range(5, 10):\n    if street == 7:\n        break\n    print("Plow Street", street)',
   ask="How do you fix it?",
   options=[dict(t="Move the print above the if, so that 7 comes too late", why="Then Street 7 gets printed, and the loop still ends there. Streets 8 and 9 would still be missing."),
            dict(t="Change break to continue, so only this round is skipped", why="Yes. break ends the whole loop. continue drops Street 7 and goes on with 8 and 9."),
            dict(t="Change the range to (5, 7), so that it never gets to 7", why="That does leave out 7, but it leaves out 8 and 9 as well. The list would be just as short.")],
   answer=1),
  dict(happened="It's 5 o'clock. Four streets are left. Each one needs 3 passes, and a pass takes 5 minutes. Lena wants one number for the radio: all the minutes together.",
   see=["The screen shows four lines, not one", "4 streets with 3 passes of 5 minutes make 60"], need="One line with the full time.",
   code='minutes = 0\nfor street in range(1, 5):\n    for trip in range(1, 4):\n        minutes = minutes + 5\n    print("Minutes:", minutes)',
   ask="Where does the print line belong?",
   options=[dict(t="Pushed in by 8 spaces, right below the line that adds", why="There it belongs to the inner loop. It would print after every pass, so 12 lines."),
            dict(t="Pushed in by 4 spaces, but above the loop with trip", why="It would still print once per street. It would even start with 0, because nothing has been added yet."),
            dict(t="At the left edge, with no spaces, below both loops", why="Yes. Only after both loops are done is the sum complete. Then it prints one time: 60.")],
   answer=2),
 ],
 end="At 6:40 the last truck rolls in, and the bus leaves on time. Lena pins the printed list to the wall and writes on it: use this one next time.")

EXERCISE = dict(title="Snowfall tracker",
 intro="Write a program for a weather hut on a mountain. It asks for the snow of each day, adds it up, finds the first deep day, and ends with a countdown. A deep day has 8 inches or more.",
 steps=["Ask how many days there are, as a whole number.", "Loop over the days, starting at day 1. Each round, ask for the inches and add them to a total.", "Remember the number of the first day with 8 inches or more. Start with first = 0, which means none yet.",
        "Print the total, like this: Total: 16 inches", "Print First deep day: 2 if there was one. If not, print No deep day.", "Count down with a while loop: 3, 2, 1, each on its own line. Then print Go!"],
 instructions="Ask for the days and the snow, then print the total, the first deep day and a countdown.",
 starter='# 1: ask how many days\n\n# 2: total and first both start at 0\n\n# 3: loop over the days, ask for inches, add them up\n#    and remember the first day with 8 or more\n\n# 4: print the total\n\n# 5: print the first deep day, or No deep day\n\n# 6: count down 3, 2, 1 with while, then print Go!\n',
 stdin="3\n2\n9\n5",
 solution='days = int(input("How many days? "))\ntotal = 0\nfirst = 0\nfor day in range(1, days + 1):\n    inches = int(input(f"Inches on day {day}? "))\n    total = total + inches\n    if inches >= 8 and first == 0:\n        first = day\nprint(f"Total: {total} inches")\nif first == 0:\n    print("No deep day")\nelse:\n    print(f"First deep day: {first}")\nn = 3\nwhile n > 0:\n    print(n)\n    n = n - 1\nprint("Go!")\n',
 hints=["Use range(1, days + 1), so the loop variable is the real day number.", "To keep only the first deep day, ask two things: inches >= 8 and first == 0. After that, first is no longer 0.", "The countdown is n = 3 and then while n > 0: print n and take away 1. Go! comes after the loop, at the left edge."],
 tests='''def go(*a): return [x.strip() for x in __run__(list(a)).split("\\n")]
def has(L, t): return any(x.endswith(t) for x in L)
one = go("3", "2", "9", "5")
assert has(one, "Total: 16 inches"), "For 2, 9 and 5 there should be a line that says Total: 16 inches."
assert has(one, "First deep day: 2"), "Day 2 had 9 inches, so there should be a line that says First deep day: 2."
two = go("4", "1", "8", "3", "10")
assert has(two, "Total: 22 inches"), "For 1, 8, 3 and 10 the total should be 22 inches."
assert has(two, "First deep day: 2"), "With 1, 8, 3 and 10, day 2 is the first deep one. Exactly 8 counts, and a later day must not replace it."
three = go("2", "1", "4")
assert has(three, "No deep day"), "With only 1 and 4 inches it should say No deep day."
assert not any("First deep" in x for x in three), "With only 1 and 4 inches there is no first deep day to print."
assert one[-4:] == ["3", "2", "1", "Go!"], "The last four lines should be 3, 2, 1 and Go! They are: " + ", ".join(one[-4:])
assert "while " in __src__, "Use a while loop for the countdown."
print("PASS")''')
