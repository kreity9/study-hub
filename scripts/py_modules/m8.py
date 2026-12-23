# Module 8. Outputs and error messages are NOT typed here: make_py.py runs every program and fills them in.
MINUTES = 70
GOALS = ["Save text in a file, and read it again", "Read an error message and know what kind it is", "Keep a program running when something goes wrong, with try and except",
         "Deal with a file that isn't there", "Build a number guessing game out of everything you know", "Know what to learn next on the way to AI engineering"]
PICTURE = dict(src="img/pic/py-8.webp", alt="An open wooden chest in the snow under a pine, with rolled up papers inside and a lantern standing next to it",
  text="Variables are gone when a program ends. A file is like this chest. What you put in is still there tomorrow.")

LESSON = [
 dict(id="write", heading="Save something in a file",
  words=[['open("log.txt", "w")', "Opens a file for writing. Makes it if it isn't there"], ["with", "Keeps the file open for the lines below, then closes it"], ['"a"', "Adds to the end and keeps what is there"], ["\\n", "Starts a new line in the text"]],
  idea="When a program ends, its variables are gone. What you write into a file stays. Open it in a with block, and Python closes it for you, even if something goes wrong. The letter \"w\" means write, and it erases everything that was in the file. The letter \"a\" means append, and it adds at the end. Unlike print(), write() doesn't start a new line, so you put \\n there yourself.",
  picture="A guest book. With \"a\" you write under the last guest. With \"w\" you tear out all the pages first.",
  examples=[
   dict(say="Write two lines, then look at what's in the file.", code='with open("cocoa_log.txt", "w") as f:\n    f.write("Monday: 2 cups\\n")\n    f.write("Tuesday: 3 cups\\n")\n\nwith open("cocoa_log.txt") as f:\n    print(f.read())'),
   dict(say="Add a line later, with \"a\". The first one is still there.", code='with open("cocoa_log.txt", "w") as f:\n    f.write("Monday: 2 cups\\n")\n\nwith open("cocoa_log.txt", "a") as f:\n    f.write("Tuesday: 3 cups\\n")\n\nwith open("cocoa_log.txt") as f:\n    print(f.read())'),
   dict(say="Only text can go in. Turn a number into text with str() first.", code='cups = 5\nwith open("cups.txt", "w") as f:\n    f.write(str(cups))\nprint("saved")')],
  mistake=dict(say="Forgetting the \\n. Everything ends up in one long line.", code='with open("log.txt", "w") as f:\n    f.write("Monday")\n    f.write("Tuesday")\n\nwith open("log.txt") as f:\n    print(f.read())', fix='with open("log.txt", "w") as f:\n    f.write("Monday\\n")\n    f.write("Tuesday\\n")\n\nwith open("log.txt") as f:\n    print(f.read())', silent=True),
  turn=dict(task="Save a shopping list in a file called list.txt. It has two lines: eggs on the first and rice on the second.",
   starter='# open list.txt for writing, and write two lines\n\n\nprint("saved")\n',
   tests='''assert "open(" in __src__, "Start with: with open(\\"list.txt\\", \\"w\\") as f:"
try:
    with open("list.txt") as f:
        t = f.read()
except FileNotFoundError:
    t = None
assert t is not None, "There is no file called list.txt yet. Check the name and the \\"w\\"."
assert t.strip(), "list.txt is there, but it's empty. Use f.write()."
assert "eggsrice" not in t, "Both words stand on one line. Put \\\\n at the end of the first one."
assert t.strip().split("\\n") == ["eggs", "rice"], "The file should have eggs on line 1 and rice on line 2. It says: " + ", ".join(t.strip().split("\\n"))
print("PASS")''',
   hint='f.write("eggs\\n") and then the same with rice.', answer='with open("list.txt", "w") as f:\n    f.write("eggs\\n")\n    f.write("rice\\n")\n\nprint("saved")')),

 dict(id="read", heading="Read it back",
  words=[["f.read()", "The whole file as one text"], ["for line in f:", "One line per round"], ["line.strip()", "Takes off the \\n at the end of the line"]],
  idea="Leave out the letter, and open() only reads. With read() you get the whole file as one text. With a for loop you get one line at a time. Each line still has its \\n at the end, so clean it with strip(). Everything from a file is text, so numbers need int() or float(). Python looks for the file in the folder where your program runs.",
  picture="Take the guest book from the shelf. Read it all at once, or one line after the other with your finger on the page.",
  examples=[
   dict(say="Line by line, without the \\n.", code='with open("trails.txt", "w") as f:\n    f.write("Bear Paw\\nMoonlight\\n")\n\nwith open("trails.txt") as f:\n    for line in f:\n        print(line.strip())'),
   dict(say="Put the lines in a list, and you can use them after the file is closed.", code='with open("trails.txt", "w") as f:\n    f.write("Bear Paw\\nMoonlight\\n")\n\nnames = []\nwith open("trails.txt") as f:\n    for line in f:\n        names.append(line.strip())\nprint(names)'),
   dict(say="One number in a file. Make it a number again before you do math.", code='with open("cups.txt", "w") as f:\n    f.write("5")\n\nwith open("cups.txt") as f:\n    cups = int(f.read())\nprint(cups + 1)')],
  mistake=dict(say="Calling read() twice. The first one is already at the end of the file, so the second one finds nothing.", code='with open("cups.txt", "w") as f:\n    f.write("5")\n\nwith open("cups.txt") as f:\n    print("First:", f.read())\n    print("Second:", f.read())', fix='with open("cups.txt", "w") as f:\n    f.write("5")\n\nwith open("cups.txt") as f:\n    text = f.read()\n    print("First:", text)\n    print("Second:", text)', silent=True),
  turn=dict(task="The file steps.txt holds how many steps you walked on three days, one number per line. Add them up and print the total.",
   starter='with open("steps.txt", "w") as f:\n    f.write("4000\\n7500\\n1200\\n")\n\ntotal = 0\n# open steps.txt, go through the lines and add each number\n\nprint(total)\n',
   tests='''assert __out__.strip() != "0", "The total is still 0. Open the file and loop over it: for line in f:"
assert __out__.strip() != "1200", "Only the last number is left. Add each one to the old total."
assert __out__.strip() == "12700", "It should print 12700. It prints: " + (__out__ or "nothing")
assert __src__.count("open(") >= 2, "Right number. Now let the program read it out of the file."
print("PASS")''',
   hint="Inside the loop: total = total + int(line). int() doesn't mind the \\n.", answer='with open("steps.txt", "w") as f:\n    f.write("4000\\n7500\\n1200\\n")\n\ntotal = 0\nwith open("steps.txt") as f:\n    for line in f:\n        total = total + int(line)\n\nprint(total)')),

 dict(id="errors", heading="Error messages are on your side",
  words=[["exception", "An error that happens while the program runs"], ["traceback", "The whole message Python shows when it stops"], ["ValueError", "Right type, but the value doesn't fit"], ["TypeError", "Wrong type, like text plus a number"]],
  idea="When something goes wrong, Python raises an exception and stops. The message it shows is called a traceback. Read the last line first. It says what kind of error it is and gives a short reason. The lines above it show where it happened. You've met most kinds already, and each one points at a different mistake.",
  picture="A smoke alarm is loud and annoying. But it tells you which room to go to.",
  fig=dict(boxes=[dict(name="NameError", value="unknown name", note="typo?"), dict(name="KeyError", value="key is missing", note="dictionary"), dict(name="IndexError", value="no such place", note="list"), dict(name="FileNotFoundError", value="no such file", note="open()")], caption="Four kinds, and where to look first."),
  examples=[
   dict(say="int() does take text. But this text isn't a whole number, so it's a ValueError.", code='print(int("abc"))', breaks=True, after="Tap Run, then open Python's own error. Read its last line first. It even shows you the text that didn't fit."),
   dict(say="Text plus a number. The types don't go together, so it's a TypeError.", code='depth = 12\nprint("Snow: " + depth)', breaks=True),
   dict(say="The line number is in there too. The second line is the problem.", code='trails = ["Bear Paw", "Moonlight"]\nprint(trails[2])', breaks=True)],
  mistake=dict(say="Looking for the bug in the wrong place. Read which name Python doesn't know. It's a typo on line 2, not a problem with print().", code='snowfall = 12\nprint(snowfal)', fix='snowfall = 12\nprint(snowfall)'),
  turn=dict(task="Which error would each line give? Write the name of the error between the quotes. You can try a line out by taking away its # sign.",
   starter='# int("ten")\nfirst = ""\n\n# [1, 2, 3][7]\nsecond = ""\n\n# {"a": 1}["b"]\nthird = ""\n\nprint(first, second, third)\n',
   tests='''assert first or second or third, "Write an error name between the quotes, like \\"NameError\\"."
assert first.strip() == "ValueError", "First one: int() is fine with text, but ten is not written in digits. The value doesn't fit."
assert second.strip() == "IndexError", "Second one: this is a list, and it has no place 7."
assert third.strip() == "KeyError", "Third one: this is a dictionary, and it has no key b."
print("PASS")''',
   hint="A value that doesn't fit, a place that isn't there, and a key that isn't there.", answer='first = "ValueError"\nsecond = "IndexError"\nthird = "KeyError"\n\nprint(first, second, third)')),

 dict(id="try", heading="Have a plan B",
  words=[["try:", "Try these lines, they might go wrong"], ["except ValueError:", "What to do if this kind of error happens"], ["pass", "Do nothing"]],
  idea="Some errors aren't your fault. A person types abc where a number should be. Put the risky line in a try block, and your plan B in an except block. If all goes well, Python skips the except part. Always name the error you expect. If you catch every kind, you also hide your own bugs. And keep the try block small.",
  picture="A trapeze artist with a net. If the jump works, nobody needs the net. If not, the show goes on.",
  examples=[
   dict(say="The text isn't a number, so plan B runs.", code='text = "abc"\ntry:\n    number = int(text)\nexcept ValueError:\n    number = 0\nprint(number)'),
   dict(say="The same lines with good text. The except part gets skipped.", code='text = "42"\ntry:\n    number = int(text)\nexcept ValueError:\n    number = 0\nprint(number)'),
   dict(say="Ask again until it works. break only runs if int() was happy.", code='while True:\n    text = input("How many tickets? ")\n    try:\n        count = int(text)\n        break\n    except ValueError:\n        print("Please type a whole number.")\nprint("You get", count)', stdin="two\n2"),
   dict(say="Inside a loop, pass means: do nothing, go on with the next one.", code='total = 0\nfor text in ["4", "oops", "6"]:\n    try:\n        total = total + int(text)\n    except ValueError:\n        pass\nprint(total)')],
  mistake=dict(say="Naming the wrong error. int() gives a ValueError here, so a plan for KeyError doesn't help.", code='try:\n    number = int("abc")\nexcept KeyError:\n    number = 0\nprint(number)', fix='try:\n    number = int("abc")\nexcept ValueError:\n    number = 0\nprint(number)'),
  turn=dict(task="Ask for a number and print the double of it. If somebody types something else, print: That's not a number",
   starter='text = input("Number? ")\nprint(int(text) * 2)\n',
   stdin="seven",
   tests='''def go(t):
    return __run__([t]).split("? ")[-1].strip().split("\\n")[1:]
assert "try:" in __src__, "Put the line with int() into a try block."
assert go("21") == ["42"], "For 21 it should print 42. It prints: " + ", ".join(go("21"))
assert go("seven") == ["That's not a number"], "For seven it should only print: That's not a number. It prints: " + ", ".join(go("seven"))
print("PASS")''',
   hint='try: and the print below it, pushed in. Then except ValueError: and the other print. Use double quotes around That\'s.', answer='text = input("Number? ")\ntry:\n    print(int(text) * 2)\nexcept ValueError:\n    print("That\'s not a number")')),

 dict(id="missing", heading="When the file isn't there",
  words=[["FileNotFoundError", "There is no file with that name"], ["{}  [ ]  \"\"", "Good starting values when there is nothing yet"]],
  idea="The first time somebody runs your program, there is no saved file yet. Reading it gives a FileNotFoundError. That's normal, so plan for it. Put the whole with block inside try. In except, start with something empty: an empty text, an empty list, or 0. Then the rest of the program works either way.",
  picture="You open the fridge and there is no milk. You don't call off breakfast, you have toast.",
  examples=[
   dict(say="No file, so data starts empty.", code='try:\n    with open("nothing_here.txt") as f:\n        data = f.read()\nexcept FileNotFoundError:\n    data = ""\nprint(len(data))'),
   dict(say="A function that always gives you a number.", code='def load_cups():\n    try:\n        with open("cups.txt") as f:\n            return int(f.read())\n    except FileNotFoundError:\n        return 0\n\nprint(load_cups())\nwith open("cups.txt", "w") as f:\n    f.write("8")\nprint(load_cups())'),
   dict(say="Start a file if there is none, and go on with it if there is. Here it runs two times.", code='for day in ["Friday", "Saturday"]:\n    try:\n        with open("visits.txt") as f:\n            visits = int(f.read())\n    except FileNotFoundError:\n        visits = 0\n    visits = visits + 1\n    with open("visits.txt", "w") as f:\n        f.write(str(visits))\n    print(day, visits)')],
  mistake=dict(say="Opening the file above the try. The error happens before the net is there.", code='f = open("nothing_here.txt")\ntry:\n    data = f.read()\nexcept FileNotFoundError:\n    data = ""\nprint("Notes:", data)', fix='try:\n    with open("nothing_here.txt") as f:\n        data = f.read()\nexcept FileNotFoundError:\n    data = ""\nprint("Notes:", data)'),
  turn=dict(task="Print what is in diary.txt. If there is no such file, print: Your diary is empty",
   starter='with open("diary.txt") as f:\n    print(f.read())\n',
   tests='''assert "try:" in __src__, "Put the with block inside a try block."
assert __out__.strip() == "Your diary is empty", "There is no diary.txt yet, so it should print: Your diary is empty. It prints: " + (__out__ or "nothing")
with open("diary.txt", "w") as f:
    f.write("Dear diary")
assert __run__([]).strip() == "Dear diary", "I made a diary.txt with a line in it. Now your program should print that line."
print("PASS")''',
   hint="try: then the two old lines, pushed in. Then except FileNotFoundError: and a print.", answer='try:\n    with open("diary.txt") as f:\n        print(f.read())\nexcept FileNotFoundError:\n    print("Your diary is empty")')),

 dict(id="game", heading="A guessing game",
  words=[["import random", "Gets Python's box of chance tools"], ["random.randint(1, 20)", "A random whole number from 1 to 20, both included"], ["tries += 1", "Short for tries = tries + 1"]],
  idea="Now you put it all together. The program picks a secret number, and you guess until you've got it. You need a loop, input(), int() with a plan B, and if with elif. New here is import. It brings in tools that aren't there from the start. Take it one step at a time: first make it work with a secret you know, then let Python pick one.",
  picture="Hot and cold, the game where someone hides a sock. Too low, too high, warmer, there it is.",
  examples=[
   dict(say="Three rolls of a die. Run it a few times, it changes.", code='import random\nfor i in range(3):\n    roll = random.randint(1, 6)\n    print(roll >= 1 and roll <= 6)'),
   dict(say="The heart of the game, with a secret you know.", code='secret = 8\ntries = 0\nfor guess in [3, 12, 8]:\n    tries += 1\n    if guess < secret:\n        print("Too low")\n    elif guess > secret:\n        print("Too high")\n    else:\n        print(f"You got it in {tries} tries!")'),
   dict(say="A real person types nonsense too. continue goes back up, so that one doesn't count.", code='secret = 8\ntries = 0\nwhile True:\n    text = input("Guess: ")\n    try:\n        guess = int(text)\n    except ValueError:\n        print("Please type a whole number.")\n        continue\n    tries += 1\n    if guess == secret:\n        print(f"You got it in {tries} tries!")\n        break\n    print("Nope")', stdin="5\nhuh\n8", after="Change line 1 to secret = random.randint(1, 20), put import random at the top, and you have a real game.")],
  mistake=dict(say="Comparing text with a number. input() gives you \"8\", and that's never the same as 8.", code='secret = 8\nguess = "8"\nif guess == secret:\n    print("You got it!")\nelse:\n    print("Nope")', fix='secret = 8\nguess = int("8")\nif guess == secret:\n    print("You got it!")\nelse:\n    print("Nope")', silent=True),
  turn=dict(task="Finish the game. For each guess print Too low or Too high. When it's right, print You got it! and stop. The secret stays 8, so you can test it.",
   starter='secret = 8\nwhile True:\n    guess = int(input("Guess: "))\n    # too low, too high, or right?\n    break\n',
   stdin="3\n12\n8",
   tests='''def go(a):
    t = __run__(a)
    return [w for w in ["Too low"] * t.count("Too low") + ["Too high"] * t.count("Too high") + ["You got it!"] * t.count("You got it!")]
assert go([8]) == ["You got it!"], "If the first guess is 8, it should only print You got it!"
try:
    r = go([3, 12, 8])
except EOFError:
    r = None
assert r is not None, "It asks for one more guess after the right one. Put break where the guess is right."
assert r == ["Too low", "Too high", "You got it!"], "For 3, 12 and 8 it should print Too low, Too high and You got it! It prints: " + ", ".join(r)
print("PASS")''',
   hint="if guess < secret, elif guess > secret, else. The break belongs in the else part.", answer='secret = 8\nwhile True:\n    guess = int(input("Guess: "))\n    if guess < secret:\n        print("Too low")\n    elif guess > secret:\n        print("Too high")\n    else:\n        print("You got it!")\n        break')),

 dict(id="next", heading="Where to go from here",
  words=[["role", "Who is talking, you or the AI"], ["content", "What was said"]],
  idea="You now know the parts that AI programs are made of. A chat with an AI is a list of dictionaries, and each one holds a role and a message. The code around it is loops, functions, files and try. Next, build small things of your own and keep them on GitHub, so others can see them. Next to this, the AI course here explains tokens, prompts and agents. After that you can call an AI model from your own Python code.",
  picture="You've learned the chords. Now you play songs.",
  examples=[
   dict(say="This is what a chat looks like inside a program.", code='chat = [\n    {"role": "user", "content": "How do I wax skis?"},\n    {"role": "assistant", "content": "Clean them first."},\n]\nfor message in chat:\n    print(message["role"] + ":", message["content"])'),
   dict(say="Pick out only what you asked. It's the loop and the if you know from the module on dictionaries.", code='chat = [\n    {"role": "user", "content": "Is ice slippery?"},\n    {"role": "assistant", "content": "Yes, very."},\n    {"role": "user", "content": "Even with boots?"},\n]\nfor message in chat:\n    if message["role"] == "user":\n        print(message["content"])'),
   dict(say="A pretend AI. Later, a real model takes the place of this function.", code='def fake_ai(text):\n    if "snow" in text.lower():\n        return "Bring warm boots."\n    return "Tell me more."\n\nchat = []\nfor question in ["Will it snow?", "I like tea"]:\n    chat.append({"role": "user", "content": question})\n    chat.append({"role": "assistant", "content": fake_ai(question)})\nprint(len(chat))\nprint(chat[1]["content"])')],
  mistake=dict(say="Guessing the name of a key. Look at the dictionary: it says content, not text.", code='message = {"role": "user", "content": "Hello"}\nprint(message["text"])', fix='message = {"role": "user", "content": "Hello"}\nprint(message["content"])'),
  turn=dict(task="Add one more message to the chat. The role is user and the content is Thanks. Then print how many messages there are.",
   starter='chat = [\n    {"role": "user", "content": "What rhymes with moon?"},\n    {"role": "assistant", "content": "Spoon."},\n]\n# add a message, then print how many there are\n',
   tests='''assert len(chat) == 3, "There should be 3 messages in chat. There are " + str(len(chat)) + ". Use append()."
assert type(chat[2]) == dict, "The new message should be a dictionary, like the two above it."
assert chat[2].get("role") == "user", "The role of the new message should be user."
assert chat[2].get("content") == "Thanks", "The content of the new message should be Thanks."
assert __out__.strip() == "3", "Now print how many there are: 3. It prints: " + (__out__ or "nothing")
print("PASS")''',
   hint='chat.append({"role": "user", "content": "Thanks"}) and then print(len(chat))', answer='chat = [\n    {"role": "user", "content": "What rhymes with moon?"},\n    {"role": "assistant", "content": "Spoon."},\n]\nchat.append({"role": "user", "content": "Thanks"})\nprint(len(chat))')),
]

QUIZ = [
 dict(q="What does this print?", code='with open("a.txt", "w") as f:\n    f.write("tea\\n")\nwith open("a.txt", "w") as f:\n    f.write("milk\\n")\nwith open("a.txt") as f:\n    print(f.read().strip())', options=["tea", "tea, milk", "milk, tea", "milk"], answer=3,
      why="Opening with \"w\" erases the file each time. Only the last writing is left."),
 dict(q="Why do you open a file in a with block?", asks="other", options=["It makes a backup of the file", "It closes the file for you", "It checks the file for typos", "It keeps the file open longer"], answer=1,
      why="When the block ends, the file gets closed, even if an error happened inside."),
 dict(q="What does this print?", code='try:\n    n = int("ten")\nexcept ValueError:\n    n = 1\nprint(n + 1)', options=["2", "11", "1", "ten1"], answer=0,
      why="The word ten can't become a number, so plan B sets n to 1. Then 1 plus 1 is 2."),
 dict(q="What does this print?", code='try:\n    n = int("10")\nexcept ValueError:\n    print("oops")\nprint(n)', options=["oops", "oops, 10", "10", "10, oops"], answer=2,
      why="int(\"10\") works, so Python skips the except part."),
 dict(q="What happens when this runs?", code='print(int("3.5"))', breaks=True, options=["It prints 3", "It stops with a ValueError", "It prints 3.5", "It stops with a NameError"], answer=1,
      why="int() only takes text that looks like a whole number. The type is right, but the value doesn't fit."),
 dict(q="What happens when this runs?", code='with open("b.txt", "w") as f:\n    f.write(5)', breaks=True, options=["The file holds a 5", "The file stays empty", "It prints 5", "It stops with a TypeError"], answer=3,
      why="write() only takes text. Use f.write(str(5))."),
 dict(q="What does this print?", code='with open("c.txt", "w") as f:\n    f.write("red\\nblue\\ngreen\\n")\nn = 0\nwith open("c.txt") as f:\n    for line in f:\n        n += 1\nprint(n)', options=["3", "1", "12", "0"], answer=0,
      why="A loop over a file gives one line per round. There are three lines."),
 dict(q="There is no file called old.txt. What does this print?", code='try:\n    with open("old.txt") as f:\n        text = f.read()\nexcept FileNotFoundError:\n    text = "new"\nprint(text)', options=["old", "None", "new", "old.txt"], answer=2,
      why="The file is missing, so the except part runs and text becomes new."),
 dict(q="Python stops and shows a long traceback. Which part do you read first?", asks="other", options=["The last line", "The first line", "The longest line", "The middle part"], answer=0,
      why="The last line names the kind of error and gives the reason. Above it you see where it happened."),
 dict(q="Which of these numbers can never come out of random.randint(1, 6)?", asks="other", options=["1", "0", "6", "3"], answer=1,
      why="Both ends count, so you get 1 to 6. The 0 is outside."),
]

ACT = dict(
 match=dict(title="Match the word to its job", pairs=[["with", "Closes the file for you at the end"], ['"w"', "Erases the old text and writes new text"], ['"a"', "Keeps the old text and adds more"], ["try", "Holds the line that might go wrong"], ["except", "Says what to do when it did go wrong"], ["traceback", "The message you see when a program stops"]]),
 predict=dict(title="What will it print?", intro="Be the computer. Keep a small piece of paper for the file, and write down what goes in.", items=[
  dict(code='with open("pets.txt", "w") as f:\n    f.write("cat\\n")\nwith open("pets.txt", "a") as f:\n    f.write("dog\\n")\nwith open("pets.txt") as f:\n    print(f.read().strip())', hint="The second time it's opened with \"a\". What happens to cat?", why="\"a\" keeps the old line and adds dog below it."),
  dict(code='total = 0\nfor t in ["4", "x", "5"]:\n    try:\n        total += int(t)\n    except ValueError:\n        print("skip")\nprint(total)', hint="Which one of the three can't become a number?", why="x goes to the except part and prints skip. 4 and 5 get added."),
  dict(code='def look(d, k):\n    try:\n        return d[k]\n    except KeyError:\n        return 0\n\nprint(look({"sun": 7}, "sun"))\nprint(look({"sun": 7}, "rain"))', hint="Is the key there or not?", why="sun is there, so you get 7. rain isn't, so plan B hands back 0."),
  dict(code='tickets = 0\nfor group in [4, 1, 3]:\n    if group > 3:\n        print("big")\n        continue\n    tickets += group\nprint(tickets)', hint="What does continue do with the lines below it?", why="4 is a big group, so continue skips the adding. Only 1 and 3 are left, and that's 4."),
  dict(code='with open("n.txt", "w") as f:\n    f.write("6")\nwith open("n.txt") as f:\n    t = f.read()\nprint(t + t)\nprint(int(t) + int(t))', hint="What comes out of a file is always text.", why="Two texts get glued to 66. Two numbers get added to 12."),
 ]),
 fix=dict(title="Fix the bug", intro="Each program is broken in one place. Run it, look at what happens, and repair it.", items=[
  dict(goal="It should put the age 12 into the file, and print: 12", code='age = 12\nwith open("dog.txt", "w") as f:\n    f.write(age)\nwith open("dog.txt") as f:\n    print(f.read())', tests='assert __out__.strip() == "12", "It should print 12. It prints: " + (__out__ or "nothing")\nassert "write(" in __src__, "The 12 has to go into the file first."\nprint("PASS")',
   hint="Read the last line of the message. What kind of thing does write() want?", solution='age = 12\nwith open("dog.txt", "w") as f:\n    f.write(str(age))\nwith open("dog.txt") as f:\n    print(f.read())', why="Files hold text, so the number has to become text first."),
  dict(goal="It should print a random number from 1 to 3.", code='pick = random.randint(1, 3)\nprint(pick)', tests='assert __out__.strip() in ["1", "2", "3"], "It should print 1, 2 or 3. It prints: " + (__out__ or "nothing")\nassert "randint(" in __src__, "Let randint() pick the number."\nprint("PASS")',
   hint="Python doesn't know the name random. Where do you get it from?", solution='import random\npick = random.randint(1, 3)\nprint(pick)', why="random is a box of extra tools. You bring it in with import, at the top."),
  dict(goal="It should print one more than the number in the file: 31", code='with open("day.txt", "w") as f:\n    f.write("30")\nwith open("day.txt") as f:\n    day = f.read()\nprint(day + 1)', tests='assert __out__.strip() != "301", "It glued a 1 on. Turn the text from the file into a number."\nassert __out__.strip() == "31", "It should print 31. It prints: " + (__out__ or "nothing")\nassert "read(" in __src__, "Take the number out of the file."\nprint("PASS")',
   hint="It says 30 in the file. But is that a number or a text?", solution='with open("day.txt", "w") as f:\n    f.write("30")\nwith open("day.txt") as f:\n    day = int(f.read())\nprint(day + 1)', why="Everything you read from a file is text. int() makes it a number again."),
  dict(goal="It should print Ann and Joe, with no empty line between them.", code='with open("team.txt", "w") as f:\n    f.write("Ann\\nJoe\\n")\nwith open("team.txt") as f:\n    for line in f:\n        print(line)', tests='assert "\\n\\n" not in __out__, "There is still an empty line. Each line from the file brings its own \\\\n along."\nassert __out__.strip() == "Ann\\nJoe", "It should print Ann and then Joe."\nassert "for " in __src__, "Keep the loop and repair it."\nprint("PASS")',
   hint="The line has a \\n at the end, and print() adds another one.", solution='with open("team.txt", "w") as f:\n    f.write("Ann\\nJoe\\n")\nwith open("team.txt") as f:\n    for line in f:\n        print(line.strip())', why="strip() takes the \\n off, so only the one from print() is left."),
 ]))

STORY = dict(title="Sled race night",
 setup=["Every Friday, Kofi runs the sled race under the lights. Forty kids race down the hill, and Kofi stands at the finish with a stopwatch and a laptop.",
        "The times go into a file, so the winner can be named at the end of the winter. Last Friday the file was a mess, and two kids argued about who had won.",
        "Tonight you sit next to Kofi with a cup of tea and look after the program."],
 needs="What the race needs",
 picture=dict(src="img/pic/py-8-story.webp", alt="A snowy sled hill at night with strings of lights, wooden sleds at the bottom, and a finish gate with a small table beside it"),
 steps=[
  dict(happened="Lena comes in first, and Kofi saves the time. Then Omar comes in, and Kofi saves that one too. You look into the file: only Omar is in there.",
   see=["The program opens times.txt again for each racer", "Lena's line was there a minute ago"], need="A new line goes below the old ones, and nothing gets lost.",
   ask="How should the program open the file?", codeopts=True,
   options=[dict(t='open("times.txt", "w")', why="That's what ate Lena's time. This letter empties the file every time it's opened."),
            dict(t='open("times.txt", "r")', why="This one is only for reading. Omar's time couldn't be written at all."),
            dict(t='open("times.txt", "a")', why="This letter adds at the end. Lena's line stays, and Omar's goes below it.")],
   answer=2, check=dict(code='with open("times.txt", "w") as f:\n    f.write("Lena 41\\n")\nwith @@ as f:\n    f.write("Omar 39\\n")\nwith open("times.txt") as f:\n    print(f.read().strip())', tests='assert __out__=="Lena 41\\nOmar 39"\nprint("PASS")')),
  dict(happened="Nothing gets lost now. But when Kofi opens the file after five more kids, it's hard to read. All names and times stand in one long row.",
   see=["The file says: Omar 39Mia 44Ben 47", "All times are right, and none is missing"], need="One racer per line in the file.",
   code='with open("times.txt", "w") as f:\n    for racer in ["Omar 39", "Mia 44", "Ben 47"]:\n        f.write(racer)\nwith open("times.txt") as f:\n    print(f.read())',
   ask="What do you change?",
   options=[dict(t="Add \\n to the end of each text you write to the file", why="Right. write() puts down exactly what you give it. The new line has to be part of the text."),
            dict(t="Use print(racer) in the loop, and not f.write(racer)", why="Then the names show up on the screen, one per line. But the file stays empty."),
            dict(t="Open the file again for each racer inside of the loop", why="With \"w\" that empties it each time. With \"a\" it still goes on in the same row.")],
   answer=0),
  dict(happened="Kofi's fingers are cold. The next time is 41 seconds, but Kofi hits the letter l: 4l. The program stops, and three kids are already waiting at the finish.",
   see=["The line that stops is seconds = int(text)", "You put that line into a try block"], need="Catch typing mistakes like this one, but don't hide other bugs.",
   ask="Which line comes after the try block?", codeopts=True,
   options=[dict(t="except IndexError:", why="That's for a place in a list that doesn't exist. There is no list in this line, only a text that doesn't fit."),
            dict(t="except ValueError:", why="int() takes texts, but 4l isn't a whole number. The value doesn't fit, and Kofi gets asked again."),
            dict(t="except NameError:", why="That's for a variable Python doesn't know. text exists, it just has a letter in it.")],
   answer=1, check=dict(code='text = "4l"\ntry:\n    seconds = int(text)\n@@\n    seconds = None\nprint(seconds)', tests='assert __out__=="None"\nprint("PASS")')),
  dict(happened="All forty kids are down. The program reads the times back and shows the fastest one. It says 102 seconds. That was little Paul, who stopped halfway to build a snowman.",
   see=["The file has 39, 44 and 102", "There is no error message"], need="The smallest number should win, and that's 39.",
   code='with open("only_times.txt", "w") as f:\n    f.write("39\\n44\\n102\\n")\n\ntimes = []\nwith open("only_times.txt") as f:\n    for line in f:\n        times.append(line.strip())\nprint(min(times))',
   ask="Why does Paul win?",
   options=[dict(t="strip() cuts off the first digit of every time in the file", why="strip() only takes off spaces and the \\n at the two ends. All the digits are still there."),
            dict(t="The times are still text, so they get sorted like words", why="Right. In text, 102 comes before 39, because 1 comes before 3. Use int(line) and 39 wins."),
            dict(t="min() can only look at the last line that got added", why="min() looks at the whole list. With real numbers in the list, it would give you 39.")],
   answer=1),
  dict(happened="Next week the race moves to another hill, with another laptop. There is no times.txt on it yet. The program stops before the first kid has even sat down. You add a plan B to the function that loads the times.",
   see=["The function gives back a list of lines", "The next line of the program is print(len(load()))"], need="With no file, the program should go on and say 0 races.",
   code='def load():\n    with open("times.txt") as f:\n        return f.read().split("\\n")\n\nprint(len(load()))', breaks=True,
   ask="What should the function do if there is no file?",
   options=[dict(t="Give back an empty list", run="return []", why="The rest of the program expects a list. An empty one works, and len() says 0."),
            dict(t="Give back the number 0", run="return 0", why="It sounds right, but len() can't count a number. The program would stop one line later."),
            dict(t="Print that it's missing", run='print("No file")', why="After that the function gives back None, and len() can't count None. A message alone isn't enough.")],
   answer=0, check=dict(code='def load():\n    try:\n        with open("times.txt") as f:\n            return f.read().split("\\n")\n    except FileNotFoundError:\n        @@\n\nprint(len(load()))', tests='assert __out__=="0"\nprint("PASS")')),
 ],
 end="Omar wins with 39 seconds, and this time nobody argues, because it says so in the file. Paul gets a prize too. It's for the best snowman ever built during a race.")

EXERCISE = dict(title="Guessing game toolkit",
 intro="A game is easier to build and test when it's made of small functions. Write four of them: one reads a guess, one plays the game, and two take care of the score.",
 steps=["parse_guess takes a text. It gives back the whole number in it, or None if it isn't one.",
        "play_game takes secret and guesses, a list of texts. It goes through them in order and skips the ones that aren't numbers. It gives back how many real guesses it took, or None if nobody got it.",
        "save_score takes filename and score, and writes the score into that file.",
        "read_score takes filename. It gives back the score as a number, or None if there is no such file.",
        "Try them out at the bottom and print what you get."],
 instructions="Write four functions for a guessing game, then try them out at the bottom.",
 starter='# 1: def parse_guess(text):\n\n\n# 2: def play_game(secret, guesses):\n\n\n# 3: def save_score(filename, score):\n\n\n# 4: def read_score(filename):\n\n\n# 5: try them out\n',
 solution='def parse_guess(text):\n    try:\n        return int(text)\n    except ValueError:\n        return None\n\ndef play_game(secret, guesses):\n    tries = 0\n    for text in guesses:\n        guess = parse_guess(text)\n        if guess is None:\n            continue\n        tries += 1\n        if guess == secret:\n            return tries\n    return None\n\ndef save_score(filename, score):\n    with open(filename, "w") as f:\n        f.write(str(score))\n\ndef read_score(filename):\n    try:\n        with open(filename) as f:\n            return int(f.read())\n    except FileNotFoundError:\n        return None\n\nresult = play_game(8, ["3", "huh", "12", "8"])\nprint(result)\nsave_score("best.txt", result)\nprint(read_score("best.txt"))\n',
 hints=["parse_guess is a try with return int(text), and an except ValueError with return None.", "In play_game, call parse_guess for each text. If you get None, continue. Otherwise tries += 1, and return tries when it's the secret.", "write() only takes text, so use str(score). When you read it again, use int(). A missing file is a FileNotFoundError."],
 tests='''for f in ["parse_guess", "play_game", "save_score", "read_score"]:
    assert "def " + f in __src__, "The function " + f + " isn't there yet. Check the spelling of its name."
assert parse_guess("12") == 12, "parse_guess(\\"12\\") should be the number 12."
assert parse_guess(" 7 ") == 7, "Spaces around a number are fine. parse_guess(\\" 7 \\") should be 7."
assert parse_guess("abc") is None, "parse_guess(\\"abc\\") should give back None."
g = play_game(8, ["3", "12", "8"])
assert g is not None, "play_game should give back 3 for the guesses 3, 12 and 8, but it gives back None. Do you compare numbers with numbers?"
assert g == 3, "For the guesses 3, 12 and 8 it should be 3 tries. It is " + str(g) + "."
assert play_game(8, ["huh", "8", "9"]) == 1, "The word huh isn't a guess, and nothing after the right one counts. This should be 1."
assert play_game(8, ["1", "2"]) is None, "If nobody gets it, play_game should give back None."
save_score("test_score.txt", 4)
save_score("test_score.txt", 9)
assert read_score("test_score.txt") == 9, "After saving 4 and then 9, read_score should give back the number 9."
assert read_score("no_such_file.txt") is None, "Without a file, read_score should give back None."
assert __out__.strip(), "The functions are right. Now try them out at the bottom, with print."
print("PASS")''')
