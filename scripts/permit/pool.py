"""Practice test: same questions, same right answers, fairer choices. The right answer is written first here; the script spreads the places.
Everything starts from git 99a9053, so running it twice gives the same result. A note after '||' is added to the old explanation."""
import json, os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = os.path.join(ROOT, 'src', 'permit.content.json')
T = '''
1|15½ years old|14 years old|16 years old|17 years old
2|Board a domestic flight|Pass the vision test|Register your vehicle|Buy your car insurance
3|Your license gets a restriction for lenses|You take it once more without glasses|You must bring a letter from your doctor|Your license is good only in the daytime||The restriction is called a corrective lenses restriction.
4|Have your eye doctor fill out a form|Come back for the same test after a week|Take the drive test before the vision test|Buy stronger glasses and show the receipt||The form is the Report of Vision Examination (DL 62).
5|Seven days|One day|Three days|14 days
6|1/32-inch|1/2-inch|1/8-inch|1/16-inch
8|At least two, one of them on the left|At least one, in the center of the car|At least two, one of them on the right|At least three, one of them in the center
9|Automated parallel parking|A backup camera in the car|A blind spot monitor|A mirror on the right side
11|It is against the law|It is allowed for 30 days|It is allowed in the daytime|It is allowed with an adult
12|You are named in the contract, and it allows the test|The company is named, and the car has insurance|A parent is named, and they come to the test|None of this, because rental cars are not allowed||In short: your name is on the rental contract and it does not exclude drive tests.
13|Earplugs or a headset in both ears|Earplugs or a headset in one ear|Dark sunglasses in the daytime|A phone in a holder, with a map||This means a headset or earplugs in both ears.
14|When you back up, or a control needs a hand|When there is little traffic on your road|When you drive on a straight freeway|When you hold a drink or a phone||You back up to see behind you.
15|You see less well and react later|You drive slower, so you are safer|It matters only on very long trips|It goes away when you open a window
16|14 years old or older|16 years old or older|18 years old or older|21 years old or older
17|Use hand-and-arm signals|Honk before every turn|Turn on the parking lights|Drive without any signals
18|When you can't see at least 200 feet ahead|When you drive there at night, but not in the day|When you come to a curve, even with a clear view|When you go downhill, but not when you go uphill
20|No, it is illegal|Yes, but only in fog|Yes, but only in rain|Yes, at sunset
21|When you can't see from 1,000 feet away|When you can't see from 100 feet away|When most other cars have their lights on|When the clock shows 6 p.m. or later
22|Mountain roads and tunnels|City streets with shops|Large parking lots|Streets near a school
23|Flash your hazard lights and tap the brakes|Honk a few times and drive around it|Stop at once, right where you are|Flash your high beams at the cars ahead||Turn on flashers and lightly tap the brake pedal three or four times.
24|Your turn signals|Your high beams|Your horn, twice|Your parking lights
25|You may pass when it is safe|You must never pass here|You must stop at the line|You are in a carpool lane
26|Toward the cars that come to it|Toward the middle of the road|Away from the cars that come to it|Toward the curb on the right||These are the approaching vehicles.
27|The left lane, also called fast lane|The right lane, next to the shoulder|The center lane, if there are three|The lane that leads to the exit
28|Lanes that go in the same direction|Lanes that go in opposite directions|The place where you stop for a train|The place where parking is allowed||It marks traffic lanes going in the same direction.
29|Motorcycles, if no sign forbids it|Cars that tow a small trailer|Trucks with only a driver inside|Cars that want to pass slower ones||So motorcycles may use it unless posted otherwise.
30|A barrier that you must not cross|A lane that only carpools may use|A place where slow cars pull over|A lane where cars may turn left||You must not drive on or cross it.
31|Slow down first|Use your signal|Check your mirrors|Check blind spots
32|Drive on until you can turn around safely|Stop at the side and back up slowly|Turn around right away, if nobody honks|Change lanes fast, before the turn is gone||The place must be safe and legal.
33|From a one-way street onto a one-way street|From a two-way street onto a one-way street|From a one-way street onto a two-way street|From any street, when no cars are coming
34|Turn right without a stop, but yield to walkers|Turn right without looking for people on foot|Drive straight ahead and pass the other cars|Turn right only when the light has turned green||Yield to pedestrians in the crosswalk.
35|Straight ahead, until it is safe to turn|To the left, so that you can turn faster|To the right, so that others can pass you|Half to the left, to show where you go
36|In the left lane, closest to the middle|In the right lane, closest to the curb|In the lane that has the fewest cars|In any lane that goes your direction||The middle of the street, in your direction.
38|A wide white line where you must stop|A yellow line between two directions|A white line between two traffic lanes|A line where a new speed limit starts||It comes before an intersection or crosswalk.
39|The highway traffic|You, on the ramp|The faster vehicle|The larger vehicle
40|About as fast as the traffic|Much slower than the traffic|Stopped at the end of the ramp|Faster than all of the traffic
41|One lane at a time, and look each time|All lanes at once, so it is over fast|Over the shoulder, past the slow cars|One lane at a time, without a signal||Check your blind spots each time.
42|Wait until it begins its turn|Go, because it told you its plan|Honk, and then go before it|Flash your lights, and then go
43|On a one-way street|On a narrow shoulder|In a bicycle lane|Just before a curve
44|Keep your lane and your speed|Speed up, so you stay in front|Brake hard, so it is over sooner|Drive onto the shoulder||Maintain your lane position and speed.
45|At least 3 feet longer than your vehicle|At least 1 foot longer than your vehicle|At least 20 feet longer than your vehicle|Exactly as long as your vehicle||That is three feet.
46|Within 18 inches|Within 24 inches|Within 36 inches|Within 6 feet
47|Toward the curb, to the right|Away from the curb, to the left|Straight ahead, next to the curb|Any way, if the brake is on
48|Stopping to let passengers in or out|Stopping to load boxes and furniture|Parking for as long as you want|Parking with a disabled placard||Stop only long enough to pick up or drop off passengers.
49|Parking with a disabled placard or plate|Parking for a short time to load things|Stopping to let passengers in or out|No stopping, because buses need the room||It is for a disabled person with a special placard or license plate.
51|Get off the pavement and stay in the locked car|Stop in the lane and turn on the flashers|Get off the pavement and stand behind the car|Leave the car and walk to the next exit||Park completely off the pavement. Keep the doors locked.
52|License, insurance and registration|License, birth certificate and registration|License, insurance and a bill for the car|License, insurance and a passenger list||This is proof of insurance and vehicle registration.
53|When a green light or arrow appears|When you have stopped and it is clear|When the cars next to you start to go|When nobody has come for a minute
54|A protected turn the way it points|A turn, after you yield to oncoming cars|A turn in any direction you like|A drive straight ahead, but no turn||The turn goes in the arrow's direction.
55|The protected time is about to end|Your turn is not protected at all|The protected time is about to start|Your turn is forbidden from now on||It is the protected turning time that is ending.
56|You may turn after you yield|You may turn, and others must stop|You must wait for a green arrow|You must stop before you turn||Yield to oncoming traffic.
57|Stop for them until they are across|Honk, so that they walk faster|Drive around them, if there is room|Go, because your light is green
58|The seconds left to cross the street|The seconds until people may cross|The number of lanes you must cross|The number of people who are waiting
59|Yield to people who are still crossing|Drive on, because people must wait now|Honk, so that nobody else starts to cross|Stop, and wait until the numbers are gone||Still yield to pedestrians in the crosswalk.
60|Slow down and be ready to stop|Stop completely for three seconds|Keep your speed, others must wait|Speed up and join the traffic||Be ready to stop for vehicles, bicyclists or pedestrians.
61|You are near a school|You are near a hospital|You are near a railroad|You are near road work||Drive slowly and stop for children in the crosswalk.
62|A railroad crossing is ahead|A school crossing is ahead|Two lanes merge ahead|A no-passing zone is ahead
63|Back out or turn around when it is safe|Drive on slowly until the next street|Stop there and wait for the police|Move to the shoulder and drive on
64|Stop, and then follow the right-of-way rules|Slow down, and go if nobody is there|Stop, and then let all other cars go first|Stop, and then go if your car is the largest||Stop first, then proceed.
65|Traffic on the road that goes through|Traffic on the road that ends there|The vehicle that drives faster|The vehicle that signals first
66|They are ready to cross, so yield|They are letting you go first|They want to wait for the next car|They want you to honk at them
67|A person may be crossing in front of it|The driver may want to park there|The other lane may be only for buses|The vehicle may start to roll back||You may not be able to see a pedestrian crossing.
68|Large blind spots around big vehicles|Places where trucks may not drive|Places where nobody may ever park|Areas where trucks have no speed limit||They are around trucks and big vehicles.
69|The rear wheels take a shorter path|The front wheels take a shorter path|The driver wants to see the sidewalk|The driver wants to show the turn early||Shorter than the front wheels.
70|Going slower than they really are|Going faster than they really are|Going downhill when the road is flat|Standing still when they are moving||They look like they are traveling slower.
71|Places where people wait for a bus or streetcar|Places where police cars park near a highway|Places where tired drivers can take a break|Places where cars can stop after a collision||They are spaces set aside for pedestrians waiting for buses, streetcars and trolleys.
73|In front of it|Behind it|Away from it|At a green light
74|Yes, they may share a lane|No, it is never allowed|Yes, but only on freeways|Yes, but only in the daytime||It is legal to share lanes with motorcycles.
75|Move over and slow down|Stop right behind it|Speed up to get past it|Stay in the lane next to it
76|Drive through it, then go right and stop|Stop where you are, so it can go around|Back up, until you are out of the way|Drive through it, and keep your speed||Drive to the right and stop when it is safe.
77|You can be arrested|You can get a reward|You can pass the police|You can park in the lane
78|25 mph or less|35 to 45 mph|45 to 55 mph|55 mph or more
80|A bicycle helmet|A reflective vest|A pair of gloves|Nothing special
81|300 feet|50 feet|100 feet|1,000 feet
82|Twice as high as usual|Half as high as usual|Three times as high|The same as elsewhere||The fines are doubled.
83|It must stop before it crosses|It must slow down before it crosses|It must stop only if a train comes|It must stop only when it is dark
85|A blocked view and no stop signs|A blocked view and a traffic light|A clear view and no stop signs|A clear view and four stop signs||No stop signs at any corner.
87|When gates or a flagman control it|When you see no train in either direction|When the road is dry and it is daytime|When the cars ahead of you go faster||The crossing is controlled by gates, a warning signal or a flagman.
88|The far-right lane, or one for slow vehicles|The far-left lane, so that others pass right|The middle lane, away from the ramps|The carpool lane, because you are longer||It is a lane marked for slower vehicles.
89|Move to the right|Move to the left|Speed up a little|Tap your brakes
90|A fine up to $1,000 and one year without driving|A fine up to $100 and one month without driving|A written warning, and a fine the second time|A fine up to $500, but no loss of the license||The fine is up to $1,000, with suspension of your driving privilege for one year.
91|It is about to stop, so slow down|It is broken, so drive around it|It has stopped, so stay where you are|It is empty, so you may pass it||The bus is preparing to stop; slow down and prepare to stop.
92|When it is across a divided highway|When it is across a two-lane road|When no children are on the street|When you have waited ten seconds||This means the bus is on the other side of a divided or multilane highway.
93|A 12-inch red or bright orange flag|A 4-inch red or bright orange flag|A 12-inch white or yellow flag|A flashing light on the last part||It is a square flag, 12-inch, in red or fluorescent orange.
94|A 5-inch square at the top center|A 7-inch square at the top center|A 5-inch square in the middle|Any place that you can still see past||This is the center uppermost portion.
95|Once in 18 months|Once in 6 months|Once in 36 months|Once in your life||It is any 18-month period.
97|DMV may suspend your license until you appear|The court cancels the ticket after 30 days|DMV may add a second ticket for the same thing|The court sends the ticket to your insurance||DMV may suspend your driving privilege.
98|It is a misdemeanor|It is only one point|It is a parking ticket|It is a small mistake
99|Keep your speed, then move right when safe|Tap the brakes until they stay farther back|Speed up until there is more room behind|Move to the left lane and drive slower||Maintain your course and speed, then merge right when safe to let them pass.
100|Take your foot off the accelerator|Honk until it moves away again|Follow it closely, so it notices|Change lanes at once, without a look||This creates space.
101|At the sides, a little behind the driver|In front, right under the windshield|At the back, as wide as the trunk|At the sides, right next to the mirrors||They are slightly behind the driver.
102|Turn your head over your shoulder|Turn your whole body to the side|Look into both mirrors twice|Turn the steering wheel a little||Turn only your head.
103|Before you open your car door|While you wait at a red light|After you turn off the engine|While you fill up the tank
104|Clean the windshield and wear polarized sunglasses|Turn on the high beams, so that you see more|Drive close to a truck, so that it gives you shade|Drive faster, until the road turns another way||Keep your windshield clean.
105|By half|By 5 mph|By 10 mph|Not at all
106|5 mph|10 mph|20 mph|25 mph||No more than 5 mph.
108|Bridges and overpasses|Tunnels and garages|Streets with shops|Roads near a school
109|Low-beam headlights|High-beam headlights|Only the parking lights|Only the fog lights
110|No, you need full control|Yes, it keeps the speed steady|Yes, if your vehicle is large|Yes, but only on freeways
111|Test your brakes|Park for one hour|Speed up for a mile|Turn on the heater
113|Six years old or younger|Two years old or younger|Four years old or younger|Twelve years old or younger
114|8 years old, or 4 feet 9 inches tall|5 years old, or 3 feet 4 inches tall|12 years old, or 5 feet 2 inches tall|2 years old, or 40 pounds heavy||This means 8 years old or older, or at least 4 feet 9 inches tall.
115|You and your passenger|Only your passenger|Only the car's owner|Nobody in the car
117|Run away diagonally, toward where the train comes from|Run away diagonally, the same way that the train goes|Stay in the car and try once more to start it|Get out and wave, so that the driver sees you||Get out immediately and run diagonally away, in the direction the train is coming from.
118|Headache and dizziness|Hunger and thirst|Sneezing and red eyes|Better focus than usual
119|Let it go to voicemail|Answer it, but talk fast|Read who it is, and call back|Hold it low and use the speaker
120|0.01% or higher, at any age|0.04% or higher, at any age|0.08% or higher, at any age|0.01% or higher, only under 21
121|0.04% or higher|0.01% or higher|0.08% or higher|0.10% or higher
122|5 oz of 12% wine|12 oz of 12% wine|5 oz of 5% beer|5 oz of 80 proof gin
123|Subtract 0.01% for each 40 minutes|Subtract 0.01% for each 5 minutes|Subtract 0.01% for each cup of coffee|Subtract 0.04% for each hour of sleep||These are the 40 minutes between drinks.
124|Yes, if you are impaired|No, not below the limit|Yes, but only under 21|No, not without a blood test
125|No, too much of it counts as alcohol, too|Yes, because you buy it in a pharmacy|Yes, because it has no alcohol in it|Yes, if you have a doctor's prescription||Medications like cough syrup count as alcohol if you drink excessive amounts.
126|No, not if they affect your driving|Yes, a prescription makes them legal|Yes, only illegal drugs count as DUI|Yes, if you take only the normal dose||The law sees no difference.
127|30 days|10 days|60 days|90 days
128|Within 10 days|Within 24 hours|Within 30 days|Within 6 months||It is within 10 days of the arrest.
129|Up to six months in jail|Up to six years in jail|Only a written warning|Only one point on your record
130|Up to 30 days|Up to 24 hours|Up to 10 days|Up to 6 months
131|Require a breath or blood test|Let you drive home slowly|Require a new knowledge test|Keep your car for one year
132|It is suspended for up to four years|It is suspended for up to 30 days|It is suspended, but only if it was your fault|It is not suspended if you pay the damage
134|A hit-and-run|A minor violation|A parking violation|A failure to yield
135|Leave a note with your details and tell the police|Leave a note with your phone number, and that is all|Wait for one hour, and then you are free to go|Take a photo and send it to your insurance company||The note has your name, phone number and address, and you report it to law enforcement.
137|Within five days|Within ten days|Within 30 days|Within one year
138|10 days|5 days|20 days|30 days
139|20 days|5 days|10 days|30 days
140|Until 30 minutes before sunrise|Until 30 minutes after sunrise|Until one hour before sunrise|Until the moment of sunrise
'''
old = json.loads(subprocess.check_output(['git', '-C', ROOT, 'show', '99a9053:src/permit.content.json']))['pool']
new = json.loads(json.dumps(old)); bad = []; seen = set()
for i, line in enumerate(T.strip().split('\n')):
    main, _, note = line.partition('||'); n, *o = main.split('|'); n = int(n); q = new[n]
    if len(o) != 4 or len(set(o)) != 4 or n in seen: bad.append(f'{n}: {len(o)} choices or twice')
    seen.add(n); k = (n * 7 + n // 4) % 4; w = o[1:]; w.insert(k, o[0]); q['options'] = w; q['answer'] = k
    if note: q['why'] = q['why'].rstrip() + ' ' + note
W = dict(one=1, two=2, three=3, four=4, five=5, six=6, seven=7, ten=10, twelve=12)
nums = lambda s: {str(W.get(x, x)) for x in re.findall(r'\d[\d,./½%]*|\b(?:' + '|'.join(W) + r')\b', s.lower().replace('-', ' ')) for x in [x.rstrip('.,')]} - {'1'}
for n, (a, b) in enumerate(zip(old, new)):
    was, now = a['options'][a['answer']], b['options'][b['answer']]
    miss = nums(was + ' ' + a['why']) - nums(now + ' ' + b['why'])
    if miss: bad.append(f'{n}: lost number {miss}')
    ln = [len(x) for x in b['options']]
    if max(ln) > 1.45 * min(ln) and max(ln) - min(ln) > 8: bad.append(f'{n}: lengths {ln} right={ln[b["answer"]]}')
    if a['q'] != b['q'] or a.get('ref') != b.get('ref'): bad.append(f'{n}: question changed')
d = json.load(open(F)); d['pool'] = new; t = json.dumps(d, ensure_ascii=False, indent=1); open(F, 'w').write(t)
print('changed', len(seen), 'of', len(old)); print('\n'.join(bad) or 'all fine')
from collections import Counter; print('places', dict(Counter(q['answer'] for q in new)))
