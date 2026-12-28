import sys; sys.path.insert(0,sys.path[0]); from ed import Ed
e=Ed(); r=e.r
# ---------------- the recordings
r("""const REC = ['Day 1. The volunteer gave the first bag of blood. Deep wounds close within minutes.', 'Day 9. We filled the ambulances. Every street gets ten bags.', 'Day 12. Some patients no longer sleep. They bite.', 'Day 13. The volunteer wants to stop. We said no.', 'Day 15. The machines will keep the ambulances full. Even when we are gone.', 'Day 16. The volunteer writes on every label by hand. Nobody knows why.', 'Day 17. One patient drank ten bags and did not turn into a zombie. He calls himself a lord.', 'Last day. Somebody opened the door for the volunteer. It was one of us.'];""",
"""const REC = ['Day 1. People with grey skin come in. They bite. We lock the east wing.', 'Day 3. Every second bed is a zombie now. We have no medicine.', 'Day 4. We found one of our own people on the floor, with teeth marks on the neck.', 'Day 5. He does not turn. He is immune! He gets a new name: Volunteer 1.', 'Day 6. One glass of his blood, and a zombie asked for his mother. We all cried.', 'Day 9. Ten bags for every ambulance. The machines bring them out, day and night.', 'Day 13. The blood gets old in the bags. Old blood does not heal. The machine does not understand this.', 'Last day. Somebody opened a door and carried the volunteer out. It was one of us.'];""")
# ---------------- night 1
r("""['One voice message is left. "If you hear this, do not drink from the bags. Please." It is your own voice.', """,
"""['One voice message is left. An old man, very far away: "Do not go to work tonight! People bite each other in the streets. Please call me back." You do not know the voice.', """)
r("""'"You came to us and ... Nobody forced ... I was there. I held ..." The paper is torn from top to bottom. The other half must be somewhere.'""",
"""'"You came to work and ... We found you ... You were so cold, but ..." The paper is torn from top to bottom. The other half must be somewhere.'""")
r("""'"You came to us and said: take my blood. Nobody forced you. I was there. I held your hand. Whatever they tell you tomorrow, do not forget this." Below stands only one letter: I.'""",
"""'"You came to work and never went home. We found you on the floor. You were so cold, but you were alive. I held your hand. Whatever they tell you tomorrow, do not forget this." Below stands only one letter: I.'""")
# ---------------- night 2
r("""'It shows you in front of an ambulance. You are laughing. Somebody stands next to you, but that side is torn off.'""",
"""'It shows you in blue scrubs, in front of an ambulance. You are laughing. Somebody stands next to you, but that side is torn off.'""")
r("""'You and a nurse in front of an ambulance. Both of you laugh. On the back: "Day 1. We will save everybody."'""",
"""'You and a nurse in front of an ambulance. Both of you laugh. On the back: "Night shift. The best team of the hospital."'""")
# ---------------- night 3
r("""'"I drink ten bags every night. And every night I dream the memories of somebody else."'""",
"""'"Three weeks ago I was a bus driver. Then I drank from the bags, and now I have teeth. Or did somebody bite me while I slept? I do not know it. At night I dream of a hospital where I have never been."'""")
r("""'"The blood in the bags is old. Fresh blood of the volunteer was never ..." The sentence goes on on the next page.'""",
"""'"Fresh, the blood heals. After three days ..." The sentence goes on on the next page.'""")
r("""'Only one word is printed on it: "tested." Below it somebody has written something with a pen.'""",
"""'"... it does not heal any more. It only makes hungry." Below it somebody has written something with a pen.'""")
r("""'"The blood in the bags is old. Fresh blood of the volunteer was never tested." Below, by hand: "Because the volunteer ran away."'""",
"""'"Fresh, the blood heals. After three days in a bag it does not heal any more. It only makes hungry." By hand: "Nobody tell the machines. They will not stop anyway."'""")
r("""'A figure with red eyes carries people out of a burning hospital. Below, in big letters: "THANK YOU".'""",
"""'A figure in blue clothes, with red eyes, holds the hand of a grey man. On the right the same man is not grey any more. Below, in big letters: "THANK YOU".'""")
r("""Then he is an old, tired patient." Somebody laughs""","""Then he is only a tired bus driver again." Somebody laughs""")
# ---------------- night 4
r("""['visit', 'A page with tiny writing', 'Somebody wanted to save paper. The letters are as small as ants.', 'The visitor list of the hospital is {w}. I could never read that handwriting.', [1, 'Read it with the magnifying glass', 'visitOn', 'A visitor list', 'Only one name on the last page. It is yours. "Reason of visit: wants to help."']]""",
"""['visit', 'A page with tiny writing', 'Somebody wanted to save paper. The letters are as small as ants.', 'A page from your own file lies {w}. The doctor writes as small as an ant.', [1, 'Read it with the magnifying glass', 'visitOn', 'A page from your file', '"Worked here, night shift. Found on the floor with teeth marks on the neck. No fever. He does not turn into a zombie. Nobody knows why."']]""")
r("""'Next to it, written on the wall: "The good vampire carried me out."'""","""'Next to it, written on the wall: "His blood made my mum well again."'""")
# ---------------- night 5
r("""'"Task 1: keep the ambulances full. Task 2: keep the volunteer alive. Task 3: there is no task 3."'""",
"""['"Task 1: keep the ambulances full. Task 2: keep the volunteer alive. Task 3: stop when everybody is healthy."', 'Behind task 3 stands: "not finished yet."']""")
r("""'It shows you asleep in an ambulance. A machine took it. There is one picture for every night. There are 412.'""",
"""'It shows you asleep in an ambulance. A machine took it. There is one picture for every minute. It never looked away.'""")
# ---------------- night 7
r("""['test1', 'A test result', '"Fresh blood of Volunteer 1 on a sleeping patient. He opened his eyes and asked for breakfast."', 'We tried it once, on one patient. The result is {w}.']""",
"""['test1', 'A test result', '"Fresh blood of Volunteer 1, given to a zombie. He opened his eyes and asked for breakfast."', 'The first time we tried it, nobody believed it. The result is {w}.']""")
r("""'"Old blood from the bags on the same patient." The rest of the page is torn away by teeth.'""",
"""'"Old blood from the bags, given to another zombie. He only got more ..." The rest of the page is torn away by teeth.'""")
r("""['wall', 'A message on a wall', '"It is not a sickness. It is the same blood, only too old and too much."', 'Somebody has written on a wall {w}. He understood it before all of us.']""",
"""['wall', 'A message on a wall', '"The man with the red eyes bit my brother. Now my brother is a human again and knows my name!"', 'Somebody has written on a wall {w}. Read it, then you know what your teeth can do.']""")
r("""'"Volunteer 1 woke up again. Memory removed again. Attempt 412."'""","""'"Volunteer 1 is awake. Memory: empty. Do not tell him why."'""")
# ---------------- night 8
r("""Call me." The seal shows a dragon.'""","""Call me." The seal shows a small dragon. The same dragon is on the collar of your coat.'""")
r("""['plan', 'The plan of the old church', '"As long as the four black candles burn, nothing can kill him. Every evening he puts his life into the wax."', '']]""",
"""['birth', 'A page from an old book', '"A child was born tonight, a human child. His name is Vlad. Father: Lord Drăculea. The child was given to strangers in the same night. Nobody may ever tell him."', '']]""")
# ---------------- night 9
r("""'A man in a black coat, 1476. Below: "Drăculea". The child next to him has no face any more, but wears your ring.'""",
"""'Lord Drăculea with his black crown, 1476. Next to him stands a cradle. Its paint is much newer.'""")
r("""'Hundreds of others lie under it, one for every year. Somebody has been missing somebody for a very long time.', 'Somebody brings a rose every year. They lie {w}. We never found out who it is.'""",
"""'Many others lie under it, one for every year of your life. On every one hangs a small card: "Happy birthday." Nobody ever sent them.', 'Somebody has left roses {w}, one every year. We never found out for whom.'""")
r("""['crown', 'A crown made of cables', 'It is warm. Somebody made it in your size.', 'For weeks the drones have carried cables to a place {w}. Look what they have built.']""",
"""['crowncase', 'An empty crown case', 'Red velvet, and in it the shape of a crown. Under the lid stands: "Only whoever defeats the highest lord may wear it."', 'A wooden case stands {w}. Look what is missing in it.']""")
r("""'"Blood needed to heal the whole city: 5 ..." The rest is torn off.'""","""'"To heal the whole city I need 5 litres. That is all the blood ..." The rest is torn off.'""")
r("""'"... in one body: 5 ..."', 'The rest of it is {w}. I am sorry.'""","""'"... But the blood of the highest lord ..."', 'The rest of it is {w}. Read it to the end.'""")
r("""'"Blood needed to heal the whole city: 5 litres, fresh. Blood in one body: 5 litres."'""",
"""'"To heal the whole city I need 5 litres. That is all the blood he has. But the blood of the highest lord is a hundred times stronger. Then one glass would be enough."'""")
r("""'The display lights up: "Runs only straight on. Cannot stop in time. After every fall it lies still, and one of its five locks is open." Then it goes dark again.'""",
"""'The display lights up: "Too strong for one. Twenty pairs of hands can hold it down. Then one of its five locks is open." Then it goes dark again.'""")
r("""'The figure with the red eyes stands in the sun. It smiles. It has no red eyes any more.'""",
"""'The figure with the red eyes stands in the sun, and many people stand around it. Nobody is grey any more.'""")
# ---------------- the nurse's messages
r("""'6.1': 'Every scratch heals one of them. But it costs you 5 energy, so drink enough before.'""","""'6.1': 'Every bite heals one of them. But it costs you 5 energy, so drink enough before.'""")
r("""'8.2': 'It only runs straight on. Jump aside. When its light is blue, use your claws.', '8.4': 'Put out the four candles, two hits each. And keep away from the red circle!'""",
"""'8.2': 'Press Claw close to a zombie: a short bite, and it follows you.', '8.3': 'Jump aside when it runs. Your allies hold it down. When its light is blue, use your claws.', '8.5': 'Think of the black candle! Put out all four, two hits each. And keep away from the red circle!'""")
# ---------------- the nights 1 to 3
r("""intro: ['You wake up on the floor of an ambulance. You do not know your name. You do not know how long you slept.', 'The doors are open. The city is dead. Something in you is very, very hungry.'], ask: 'Your name is on the label. Who wrote it, and why?', out: ['On the roof you find a shelter with a bed, a radio and a lamp that still burns. Somebody lived here and left in a hurry.', 'You keep the label from the blood bag. The date on it is the night the city died.'],""",
"""pic: 'bloodbag', intro: ['You wake up in an ambulance. The doors are open, and the city outside is dead. You remember nothing.', 'You wear the blue scrubs of a hospital. Next to you lies a blood bag. A name is written on it by hand: Vlad. It must be yours.', 'And you are very, very hungry.'], ask: 'Your name is on the label. Who wrote it, and why?', out: ['In the shelter stand a bed, a radio and a lamp that still burns. Somebody got it ready, and left in a hurry.', 'The clothes from the bag fit you exactly. On the collar is a small dragon. Who knows your size?', 'You keep the label from the blood bag. The date on it is the night the city died.'],""")
r("""on: [['Label', 'Your name. Written by hand. And the date of the night the city died.'], ['Voice', 'Do not stand still now.""",
"""on: [['You', 'Vlad. Is that me? Who has written it?'], ['Voice', 'Do not stand still now.""")
r("""out: () => ST.ilka === 'bitten' ? ['She did not scream. She only said: "Again."', 'Her blood was warm. But whatever she knew is gone now.'] : ['Ilka was a nurse in the hospital where it began. She says you came of your own free will.', '"The voice on your radio," she says. "Have you ever heard it breathe?"'],""",
"""out: () => ST.ilka === 'bitten' ? ['She did not scream. She only said: "I wrote your name on the bag, so that you do not forget it."', 'Her blood was warm. But whatever else she knew is gone now.'] : ['Ilka was a nurse in your hospital. "I took your blood," she says, "one bag after the other. It helped people. And I wrote your name on your bag, so that you do not forget it."', '"The voice on your radio," she says. "Have you ever heard it breathe?"'],""")
r("""ask: 'Whose blood is in the bags?', out: ['Lord Nero falls to his knees and laughs. "You think I made you? I was a patient. I only drank from the bags."', '"The bags made me. They made all of us. So ask yourself whose blood is in them. And who bit YOU? That one is older than all the bags."'],""",
"""ask: 'Did you make him, or somebody else?', out: ['Lord Nero falls to his knees and laughs. "Three weeks ago I was a bus driver. Then I woke up with teeth. Now I am a Lord."', '"Maybe it was the blood in the bags. Your blood. Maybe somebody bit me while I slept. I do not know it. Do you?" You do not know it either.'],""")
r("""'"I took your blood that night. If you bite me, I understand. If you do not, I tell you what I know."'""",
"""'"I am the nurse who took your blood. If you bite me, I understand. If you listen to me, I tell you what I know."'""")
# ---------------- the nights 4 to 7
r("""name: 'Door 4', z: 1.05, v: 8, ask: 'It was your blood, in every bag. Were you the poison or the medicine?',""",
"""name: 'Door 4', z: 1.05, v: 8, ask: 'Somebody bit you in the hospital. It was not a zombie. Who was it?',""")
r("""'The phone from the street still works. The voice on it is your own. You talk to yourself, from a time before you forgot.'""",
"""'On the old phone you find one more message. It is your own voice, from before you forgot.'""")
r("""out: ['Emil washes his hands in the ambulance for a long time. "You were Volunteer 1," he says. "Your blood healed everybody. So they wanted more, and more, and they kept it too long."', '"Fresh, it heals. Old, it makes zombies. And ten bags of it make a vampire. There is nobody in this city who does not have your blood in him."'],""",
"""out: ['Emil washes his hands in the ambulance for a long time. "You worked with us," he says. "Then the people turned into zombies. One morning we found you on the floor, with teeth marks on your neck. We all waited for you to turn. You never did."', '"You were immune. And your blood healed them! So we gave you a number: Volunteer 1. Ilka took the blood. And when the machines did not want to stop any more, I opened Door 4 for you."'],""")
r("""'If you hear this, you have forgotten again. Go to Door 4. It is on a roof.'""","""'If you hear this, you have forgotten everything. Go to Door 4. It is on a roof.'""")
r("""'"When you go to the tower, I will be there. There is something big in front of it. It must be tired out."'""",
"""'"When you go to the tower, I will be there. Something big stands in front of it. Nobody can beat it alone."'""")
r("""ask: 'Your blood heals. How much of you will be left when everybody is healed?', intro: ['Emil has worked for two days and has not slept. He holds up a small glass.', '"Old blood makes zombies. But fresh blood, straight from you... Look." In the glass something grey turns red again.'],""",
"""ask: 'Your bite can heal. What did the one want who bit you?', intro: ['Emil has worked for two days and has not slept. He holds up a small glass.', '"Fresh blood, straight from you... Look." In the glass something grey turns red again. "And your teeth are full of it. Bite them, and they wake up!"'],""")
r("""'"It works," says Emil. "But for the whole city you need to give everything. And as long as the tower speaks, it will take you back before you can."'""",
"""'"It works," says Emil. "But there are thousands of them, and you are only one. For all of them your blood has to be a hundred times stronger."'""")
r("""goal: 'Heal 15 zombies with your claws',""","""goal: 'Heal 15 zombies with your bite',""")
r("""on: [['Emil', 'Now! Your claws are full of fresh blood. Do not kill them. Every scratch heals, them and you.'], ['Emil', 'Each one costs you 5 energy. Your dogs help you: they carry your blood on their teeth.']]""",
"""on: [['Emil', 'Now! Do not claw them. Go close, press Claw and bite. Your fresh blood wakes them up.'], ['Emil', 'Every bite costs you 5 energy. Your dogs hold the zombies for you.']]""")
r("""'Lord Varga': 'He never bit me. Only you. He was so proud of you...'""","""'Lord Varga': 'Every night he asked about you. Not like a hunter. More like a...'""")
r("""radio('You', 'My blood was never the sickness. Only the old blood in the bags is.');""","""radio('You', 'My bite can heal them. So why did somebody bite ME?');""")
# ---------------- night 8
r("""ask: 'Four candles. What is he when they go out?',""","""ask: 'He is your father. Why does he want you dead?',""")
r("""And here they hide how the oldest of them can be killed, the one in the church. Find it.'],""","""And here they hide a secret about you. Every Lord knew it. Find it.'],""")
r("""'On a roof you look at the plan once more. Four black candles stand in the old church, one in every corner. As long as they burn, nothing can kill him.', 'And on the photo is a child with your ring. Why did he hide YOUR ring?'],""",
"""'On a roof you read the page once more. The man in the church, who shouts for your death every night, is Lord Drăculea. And he is your father.', 'Why does a father want his own child dead? There is only one who can tell you.'],""")
r("""'I swore... that nobody... sees the plan...'""","""'I swore... that he... never learns it...'""")
r("""'They know that the plan is gone. The whole house is awake! Run!'""","""'They know that you have read it. The whole house is awake! Run!'""")
r("""then ? 'Take the plan' : 'Go on', then ? ['Something falls out from behind the frame: the photo of a child. The child wears your ring.'] : []);""",
"""then ? 'Take the page' : 'Go on', then ? ['Something falls out of the book: a photo. A man in a black coat holds a baby. He smiles.'] : []);""")
# ---------------- films of the last night
r("""l: ['Lord Drăculea: "Hunt, children. Tonight the last one comes home."', 'He looks straight at you.']""","""l: ['Lord Drăculea: "Go! Show me how strong he is."', 'He looks straight at you.']""")
e.done()
