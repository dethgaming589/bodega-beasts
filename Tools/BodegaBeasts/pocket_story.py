"""THE QUIET AND THE SONG: the story of Bodega Beasts.  Original text.
Each beat: chapter, condition (kind, value, or-if-this-rival-is-beaten), goal shown afterwards, lines 'who|words'.
Kinds: 0 right away, 1 area, 2 rival beaten, 3 dojo trophies, 4 Goldspire crew beaten, 5 Bureau crew beaten, 6 creature caught, 7 sleepers woken, 8 region, 9 team size, 10 inside a ruin"""
WHO={'N':-1,'YOU':-2,'MARROW':1,'DOT':4,'TEMPO':5,'OPAL':7,'KOJO':12,'AMARA':13,'ZURI':15,'MALIK':16,'IFE':17,'SELAH':20,'ODESSA':24,'POPS':25,'WREN':29,'MARSH':43,'LENORA':44,'CRANE':45,'HOLT':46,'ODELIA':47}
NAME={-1:'',-2:'You',1:'Marrow',4:'Dot',5:'Tempo',7:'Miss Opal',12:'Kojo',13:'Amara',15:'Zuri',16:'Malik',17:'Grand Master Ife',20:'Selah',24:'Odessa',25:'Pops',29:'Wren',43:'Inspector Marsh',44:'Lenora Vault',45:'Sterling Crane',46:'Director Holt',47:'The Chairwoman'}
CH=[('PROLOGUE','The Jacket','Nine years ago your father walked out of Springhollow and never said why. He left you three things: a jacket with a wristband sewn into the sleeve, a little drum of a beast named Drumlo, and a note asking you not to let the valley go quiet.'),
('CHAPTER 1','Something in the Valley','Marrow, keeper of the field notes, taught you to befriend wild beasts. But a man in a navy suit was measuring the meadow. He works for Goldspire Holdings, and his papers say they mean to buy the valley, beasts and all.'),
('CHAPTER 2','Lanternport','The city is under pressure. Goldspire raises the rent and the Bureau of Quiet Streets takes the beasts. Dot knew your jacket at once: she sewed it. She and your father once ran with a crew called the Corner Five.'),
('CHAPTER 3','Ten Trophies','Nobody listens to a kid from the valley, but everybody listens to a dojo champion. Kojo told you a secret: each of the ten masters guards one verse of the Valley Song, the tune that first brought people and beasts together.'),
('CHAPTER 4','The Price List','You beat enough brokers to see what Goldspire is selling: beasts, sorted by size, with prices. Near the bottom was a line for Drumlo, and beside it one word in green ink. Reserved.'),
('CHAPTER 5','Quiet Streets','The Bureau says it protects people from noise. One tired officer told you where its trucks really go: in at the green door, out as Goldspire boxes. Two gangs, one road.'),
('CHAPTER 6','The Sleepers','Under the ruins sleep twenty ancient beasts who sang the first song. Your father was down there before you. He left a message, and a warning that somebody else is looking for them.'),
('CHAPTER 7','Going Up','You fought your way into Goldspire Tower and the Bureau Annex. With her last words, Lenora Vault told you about a machine called the Hush. Inspector Marsh died with one regret: a ledger signed O.G. on every page.'),
('CHAPTER 8','Two Keys','Two more fights, and two more lives. Sterling Crane left a gold key and an old photograph. Director Holt left a green key and the truth: a loud world once hurt somebody he loved.'),
('CHAPTER 9','The Whole Song','All ten verses are yours. The masters say the song still has a hole in the middle, where one voice is missing. It belonged to Josie, your mother.'),
('CHAPTER 10','The Vault','Under the tower you met Odelia Gray, the Chairwoman, once the fifth of the Corner Five. Her machine was built to swallow every song in the world. Drumlo kept the beat, the Hush broke, and Odelia died listening to the song.'),
('CHAPTER 11','Three Floors','In the pagoda, the Elite Three told you the rest. When Josie died, Odelia could not bear to hear the song again. Your father made a bargain to keep Springhollow safe: he would vanish, and she would leave the valley alone.'),
('CHAPTER 12','Homecoming','Behind the wooden door your father was waiting, humming. You beat him fair and square, and he gave you the last verse. It had been stitched into the lining of the jacket all along.'),
('EPILOGUE','The Loud and Lovely World','The summit guardian keeps the beat now, the streets are noisy again, and Dot keeps five chairs at the counter, two of them empty. The song belongs to whoever is singing it. Today, that is you.')]
B=[]
def beat(ch,cond,goal,text): B.append((ch,cond+(-1,)*(3-len(cond)),goal,[l.split('|',1) for l in text.strip().split('\n')]))
beat(0,(0,0),'Catch your first wild beast. Try the tall grass north of Springhollow.','''N|Springhollow, just before sunrise. A jacket hangs on the back of the door, where it has hung for nine years.
N|A silver wristband is sewn into the sleeve, with ten dark lights around it. There is a note in the pocket, folded small. You know the handwriting.
POPS|Dear @. If the jacket fits, you are old enough to read this. Drumlo is yours now. He is older than he looks, so be patient with him.
POPS|I have to go and finish something. I cannot tell you what it is, and I am sorry for that every single day.
POPS|Just promise me one thing. Whatever anybody offers you, do not let this valley go quiet. Love, Pops.
YOU|Nine years. And that is everything he wrote.
N|Something bumps your knee. Boom, boom. Drumlo looks up at you, then at the door. Boom.
YOU|All right, all right. I am coming.
MARROW|There you are, @! Look at you. That jacket never sat that well on him.
MARROW|Walk into tall grass and a wild beast may jump out. Tire it out, then fire a spark when the ring crosses the middle.
MARROW|If your team gets tired, drink from the blue spring by the houses. When you want to go far, open the world map with ^T.
MARROW|Every friend you make lights one of the lights on that band. Drumlo has the first. Now come round to my porch, I need a favor.''')
beat(1,(9,3,44),'Find Broker Finch, the man in the navy suit, just north of Springhollow.','''N|Another light blinks on. Your wristband hums, so softly that you feel it more than hear it.
MARROW|Ha! It still works! Your father used to light up all ten and dance in the fountain. Terrible dancer.
YOU|Marrow, did he ever tell you where he was going?
MARROW|He told me not to ask. So I have been not asking for nine years, and I am very tired of it.
MARROW|Here is what I do know. A man called Finch came up the south road this morning. Navy suit, gold tie, measuring tape.
MARROW|He measured the meadow. Then he measured a Burrbun. When I asked him why, he told me the price.
YOU|The price of what?
MARROW|All of it. Go and have a word with him. Bring Drumlo.''')
beat(1,(2,44),'Take the south road out of Springhollow to Lanternport.','''N|Finch leaves in a hurry. A sheet of thick gold-edged paper flutters down behind him.
YOU|Goldspire Holdings, list of planned purchases. One valley, ten towns, and everything that lives in them.
MARROW|Everything that lives in them. They mean the beasts. They mean us!
N|At the bottom, somebody has written a note by hand: Do the valley last. We have an arrangement.
YOU|An arrangement? With who?
MARROW|I do not like that word one bit. Listen, there is someone in the city who knew your father better than I did.
MARROW|Her name is Dot. She runs a bodega in Lanternport, and she never forgets a jacket.''')
beat(2,(1,1),'Go inside Dot\'s Bodega, on the north side of Lanternport.','''N|Lanternport. Brick rowhouses, white steps, bass from an open window. A green truck rolls past with its lights off.
OPAL|Mind the road, baby! That is a Bureau truck. They do not slow down, and they do not say sorry.
YOU|What is the Bureau?
OPAL|The Bureau of Quiet Streets. They took the block party first. Then the drums. Last week they took little Brickit off my own steps.
OPAL|And every time a street goes quiet, a Goldspire man turns up the next morning, asking who wants to sell.
OPAL|That jacket, though. I have seen that jacket dance on this corner. You go on and see Dot. Now, baby.''')
beat(2,(8,18,45),'Beat Closer Dana of Goldspire, on the main street in Lanternport.','''DOT|Hey hon, what can I get... oh. You are @, aren't you? Look at you. Turn around. Let me see the back.
DOT|I sewed that. Every stitch. Burned my thumb on that wristband and said a word your mother made me apologize for.
YOU|You knew my mother?
DOT|Knew her? Hon, there were five of us. The Corner Five. Linwood, that is your father. Josie, your mother. Ife. Me.
DOT|We carried the music from town to town, and the beasts came along behind us like a parade.
YOU|That is four.
N|Dot wipes a part of the counter that is already clean.
DOT|So it is. The fifth one stopped singing. That is a story for when you are stronger, and I mean that kindly.
DOT|Take this wristband. Holo cast. You call, I pick up, day or night. Now, there is a Goldspire closer leaning on my customers...''')
beat(2,(2,45),'Beat Officer Crow of the Bureau, south of the hoop court in Lanternport.','''N|Dana walks off fast. People come out onto their steps. Somebody turns a radio up, just a little.
TEMPO|Yo! Nobody ever sends them away! Do you know what that sounded like? That sounded like a first track!
TEMPO|Hear that? Wait, no. Listen. That whole corner by the court has no sound at all. That is a Bureau officer. Crow.
TEMPO|I had a tape running last time he passed. Two whole minutes of nothing. Not even birds. Who carries nothing around with them?''')
beat(3,(2,51),'Win your first dojo trophy. Kojo\'s Thunder Dojo is in Drumhollow, down the road east of Springhollow.','''N|Crow drops something as he goes: a small grey box, no bigger than a deck of cards. The air around it feels like cotton.
YOU|It is eating the sound.
DOT|Hon, do not touch that bare-handed. Bring it here. I will put it in the ice chest, under the peas.
DOT|Those two gangs will only send more. You want doors to open? You need a name that people say out loud.
DOT|There are ten dojos in ten towns. Win those trophies and nobody on this coast can pretend they did not hear you.
DOT|Start with Kojo in Drumhollow. Tell him Dot says he still owes me for the sandwich.''')
beat(3,(3,1),'Win three dojo trophies. Amara is in Blossom Ferry and Bram is in Cobblecrest.','''KOJO|Now THAT was a beat, @! Who taught you to come in on the four like that?
YOU|He did. Boom. Dot says you owe her for a sandwich.
KOJO|Ha! So you are Linwood's kid. Then I had better tell you what that trophy really is.
KOJO|Long ago, people and beasts were scared of each other. Then someone tapped a rhythm on a log, and something in the dark tapped back.
KOJO|That was the start of the Valley Song. It has ten verses, and each dojo guards one. When you win, the verse goes with you.
KOJO|Lately folks have been forgetting theirs. They wake up one day and it is just gone. Collect all ten, kid. And hurry.''')
beat(3,(3,3),'Beat four of Goldspire\'s street crew. They stand in Lanternport, Blossom Ferry, Coral Quay and beyond.','''N|Your wristband blinks. Dot appears in blue light, holding a mop like a microphone.
DOT|Three trophies! I had to sit down. Listen, hon, have you noticed anything about the jacket?
YOU|The wristband hums when I stand near a dojo. It is always the same tune.
DOT|That is Josie's tune. She used to hum it while I sewed. You would not remember. You were small enough to sleep in the hood.
YOU|What was she like?
DOT|Loud. Gloriously loud. She sang the part in the middle, the part that answers. The rest of us were just holding the door open for her.
DOT|She got sick the winter before your father left. She sang right up to the end of it. ... I am going to mop now. Go bother some brokers.''')
beat(4,(4,4),'Beat four Bureau officers. Look in Lanternport, Drumhollow, Lotus Heights and beyond.','''N|The last broker's briefcase bursts open. Inside is a catalogue, printed on paper as thick as a cracker.
YOU|Small beasts, nine ninety-nine. Medium. Large. Collector's grade. They have put a price on every kind in Marrow's book.
N|You turn to the last page. There is a drawing of a small round beast like a drum. You know the scuff on its left side.
YOU|Drumlo. No price. It just says: Reserved for the Chair.
N|Drumlo leans against your leg. For once, he does not make a sound.
DOT|I am looking at it through your wrist, hon. The Chair of what? Crane runs Goldspire. He does not take orders from furniture.
DOT|The Tower has to let you in now, but the people upstairs are strong. Find out what the Bureau has to do with this first.''')
beat(5,(5,4),'Win six dojo trophies. Seek out Nia, Rashad and Selah.','''N|The officer takes off the green cap and turns it round and round in their hands.
YOU|Where do the trucks go?
N|"In at the green door on the harbor," the officer says. "Beasts go in with a Bureau tag on. They come out in a Goldspire box."
YOU|So you seize them, and Goldspire sells them.
N|"I joined to help people sleep at night. Now I am the one who cannot." The officer hands you the cap and walks away.
TEMPO|I got all that on tape! Two gangs, one road. So who built the road?
TEMPO|Also, bad news. I played my tape of the Thunder verse, and half of it was blank. That tape was fine yesterday.
TEMPO|Get the rest of those verses, and get them quick. I will keep recording until my batteries die.''')
beat(6,(3,6),'Find the stone door of an Ancient Ruin. One stands near every town.','''SELAH|Sit. The moon verse is best explained in the dark. Before there were towns, there were twenty great beasts.
SELAH|They heard that first rhythm and sang it back so loudly that the mountains stood up. When the song was finished, they lay down to rest.
YOU|They are still here?
SELAH|Asleep under the ruins, behind sliding stones. Only somebody patient can wake them, which rules out most villains.
SELAH|But a sleeper hums, even in dreams. That hum is what holds the song together. Lately, I can hear fewer of them.
SELAH|Your father asked me the same questions, you know. He sat right there. He was going down to look.''')
beat(6,(10,0,58),'Go to Goldspire Tower in Lanternport and face Lenora Vault. This one is for keeps.','''N|The stone door will not move. Cold air slips out from under it, and a sound like a giant breathing slowly.
N|Low on the door, somebody has scratched a message with a key. The letters are nine years old. You know the handwriting.
POPS|Kid, if you got this far then you are stubborn, and you got that from your mother.
POPS|She is looking for the sleepers too. Not your mother. The other one. If she finds them all, there will be nothing left to hum along to.
POPS|Do not come looking for me yet. Get strong. Get loud. When you can beat the three at the top of the pagoda, knock on my door.
YOU|He is alive. Drumlo, he is ALIVE!
N|BOOM. Somewhere behind the stones, something very old turns over in its sleep, and smiles.''')
beat(7,(2,58),'Go to the Bureau Annex on the harbor and face Inspector Marsh. This one is for keeps.','''LENORA|So this is how it closes. Sit with me a minute. Not in that chair. The Chair is not a joke, and I would not sit in it.
YOU|Hold on! I am calling the hospital!
LENORA|No time, so listen. We sold one box in ten. The rest go downstairs, to a machine they call the Hush. It drinks sound.
LENORA|The beasts come out alive. They just come out... quiet. I went home and I looked at my cat, and I have not slept since.
LENORA|See Marsh, at the Bureau. He writes everything down. And feed my cat. Please. Her name is Invoice.
N|Her hand goes still. For a long while, nobody in the tower says a word.''')
beat(7,(2,60),'Return to Goldspire Tower and face Sterling Crane. This one is for keeps.','''MARSH|Forty-one years of service, and I finish on the floor. Untidy. Here. Take the ledger.
YOU|Save your strength. Every shipment has the same initials beside it. O.G.
MARSH|I once asked the Director who O.G. was. He told me that it was a kind of weather.
MARSH|Look at the first entry. Ten years old, one line long. It reads: Bought today, one silence, for personal use.
MARSH|That is not how a greedy person writes. That is how a person writes at a funeral. You may close the book now.
N|Inspector Marsh straightens one last button, and is gone. You write the time in the ledger. Marsh would have wanted that.''')
beat(8,(2,59),'Return to the Bureau Annex and face Director Holt. This one is for keeps.','''CRANE|Well. Nobody has ever closed ME before. No, leave it, it is too late. Take the gold key. It opens half of a door.
YOU|You were going to sell the whole valley.
CRANE|I was told not to touch the valley! It is the only property on the map that she would never let me buy. I assumed there was oil.
N|Something slips out of his fingers: an old photograph. Five young people on a street corner, laughing, with beasts all around them.
N|There is Dot, with scissors. Ife, very serious. Your father, blurry, dancing. A woman with her head thrown back, singing.
N|And beside the singer, holding her hand, a girl with bright eyes. On the back it says: Me and Josie, best friends, always. Odelia Gray.
YOU|O.G.
CRANE|I found that behind the boardroom safe. I kept it because she looks happy. I had never seen her look happy.
N|Sterling Crane looks at the ceiling of the tower he owns, as if checking the price, and then he does not look at anything.''')
beat(8,(2,61),'Win all ten dojo trophies.','''HOLT|No doctors. Let them all make noise again. I will not be here to stop you.
YOU|Why did you do it? You are not selling anything.
HOLT|My boy was seven. There was a festival. Drums, crowds, beasts running everywhere. I looked away for one moment.
HOLT|He lived. He is grown. But I heard that festival every night for twenty years, until a woman offered to turn it off.
HOLT|So I turned it off for everybody. I told myself it was kindness. Then he rang me last week. He plays the trumpet now. He was afraid to tell me.
N|He puts a green key in your palm and closes your fingers over it.
HOLT|She is under the tower. She has the Hush nearly full. If you go down there without the whole song, it will swallow you too.
N|"Tell my boy to play it loud," he says. Then Director Holt closes his eyes, and it is quiet, the way he always wanted.''')
beat(9,(3,10),'Take the lift in Goldspire Tower down to the Vault.','''ODESSA|That makes ten. Do you feel it? The air is waiting for something.
N|Your wristband lights up, then lights up again, until ten blue figures stand around you in the snow. Every master, all at once.
KOJO|On the four, everybody! And do not rush it, Imani!
N|They sing you the Valley Song, one verse each. Your wristband blazes. Then, in the middle, everyone stops for eight slow beats.
YOU|Why did you stop?
AMARA|That part belongs to the one who answers. Nobody has sung it since Josie. We leave the space for her.
ODESSA|Ten verses and a space. That is all we have to give you. It will have to be enough. You have both keys. Go down.
N|Boom, says Drumlo, right in the middle of the silence. The masters look at one another.''')
beat(10,(8,63,62),'Face the Chairwoman and break the Hush. This one is for keeps.','''N|The lift goes down for a long time. When the doors open, you cannot hear your own footsteps.
N|Behind the vault door, something enormous is turning. Every screen in the room shows the same line, and it is almost flat.
ODELIA|You have her chin. I told them you would come up through the front door, like she would have. Loudly.
YOU|You are Odelia. You were her best friend.
ODELIA|I was. Do you know what a song is, dear, after the singer is gone? It is a door that opens on an empty room.
ODELIA|Every radio. Every child skipping rope. Every beast in every hedge, humming HER part. Ten years of it.
ODELIA|So I bought a company to gather them, and a Bureau to make it lawful. When the Hush is full, it will finally stop hurting.
YOU|It will stop everything!
ODELIA|Yes. That is what I said. Now give me the little drum. He was hers before he was yours, and he is the very last piece.
N|Drumlo steps in front of you. Boom.''')
beat(10,(2,62),'Climb the pagoda in Lotus Heights and beat Zuri, first of the Elite Three.','''N|The Hush shudders. It has swallowed ten verses, and now it reaches for the silence in the middle, and there is nothing there to eat.
N|Boom, says Drumlo. Boom. Boom. The needle on every screen jumps. Something behind the vault door cracks like river ice.
N|And all the sound comes back at once: radios, rain, church bells, ten thousand beasts, and somewhere in it, a woman singing.
ODELIA|... That is her. That is the block party. She was flat on the high note, and she laughed. I had forgotten that she laughed.
YOU|You were not keeping it quiet. You were keeping her in there.
ODELIA|I thought that if I had all of it, I would have her. Oh, Josie. What did I do?
N|Her strength goes, and she sinks down on a box of gold. She looks very old, and very much like the girl in the photograph.
ODELIA|Your father did not run from you. He made a bargain with me. He would disappear, and I would leave Springhollow alone.
ODELIA|I kept my word. It is the only thing I did right. Ask Ife where he is. Go, dear. Leave the door open. I want to hear her.
N|She closes her eyes to listen, and she does not open them again. Upstairs, the whole street is singing.''')
beat(11,(2,10),'Beat Malik on the second floor of the pagoda.','''ZURI|I felt that all the way up here. The whole coast rang like a glass. That was you, was it not?
ZURI|Then you should know who we are. When the Corner Five fell apart, Ife built this place. Three floors, for three promises.
ZURI|Mine is the first: remember what happened. The night Josie died, the other four stood on that corner, and nobody could start the song.
ZURI|Linwood tried. His voice broke. Odelia put her hands over her ears and walked away, and she did not stop walking.
YOU|Nobody went after her?
ZURI|Everybody was sad, and everybody thought that somebody else would go. That is how most terrible things begin.''')
beat(11,(2,11),'Beat Grand Master Ife at the top of the pagoda.','''MALIK|The second promise is this: guard what is left. Did you never wonder why the Hush was not finished years ago?
MALIK|It needed the part that answers. Josie's part. Odelia searched every tape and every town for it.
YOU|But nobody has it. The masters just leave a space.
MALIK|Somebody has it. A man who has sat in a cave for nine years, humming one tune under his breath, so that it would not be lost.
MALIK|He could not sing it where she might hear. He could not write it down. He could not even tell his own child.
MALIK|On still nights, you can hear him from this window. He is not a very good singer. Go up. Ife is waiting.''')
beat(11,(2,12),'The wooden door in northwest Lotus Heights is open. Find your father in Homecoming Cave.','''IFE|The third promise is the hardest one. Give it back.
IFE|I have been strong for nine years, child. I let a father miss birthdays because I believed it kept you safe. I am sorry.
YOU|Did he ask about me?
IFE|Every week. When you beat Kojo, he danced. When you beat Holt, he cried. When the Hush broke, he stood up so fast that he hit his head.
IFE|I told him that he could go to you. Do you know what he said? No. Let the kid come through that door as a champion.
IFE|I think that he is simply frightened. Be kind to him. And do not go easy on him.
N|Far below, in the northwest, a wooden door creaks open.''')
beat(12,(8,61,43),'Beat Pops!','''N|The cave smells of candle wax and toast. There are marks on the wall, one for every day. There are a great many marks.
N|Around the corner, a man is humming badly. He stops. He has heard the jacket.
POPS|Do not look at the mess. I had a speech. I practiced it for nine years, and it has gone clean out of my head.
YOU|You left me a note, Pops. One note.
POPS|I know. I wrote four hundred. I burned the rest, because every one of them said where I was.
N|Boom boom boom boom boom! Drumlo hits him at the knees at full speed, and all three of you nearly go down.
POPS|Hello, old friend. You kept the beat for me. And you, @. You are angry, kid. Good. Do not tell me about it. Show me. Everything you have got!''')
beat(12,(2,43),'Catch Monolo at the Old Summit, north of Crossroads Meadow.','''N|You are both sitting on the floor, out of breath, laughing a little, and not entirely laughing.
POPS|You fight like her. No defense whatsoever. Now give me that jacket a moment. Mind the lining, Dot will have my hide.
N|He turns it inside out. Along the seam, in tiny gold thread, run line after line of notes. You have been wearing them all this time.
POPS|Josie's part. Dot stitched it in the week she passed. I hummed it down here so that nobody would think to look at a coat.
POPS|It was never hidden from you. It was always going to be yours. Go on. Do you want to hear it?
N|He hums. Drumlo keeps time. And when the space comes, the eight slow beats, you open your mouth, and you answer.
N|All ten lights come on. Across ten towns, people stop on their steps. Miss Opal puts down her brush. Dot puts down the mop.
N|In the vault under the tower, a candle burns beside a box of gold. The flame leans over, as though somebody sang past it.
POPS|Let us go home, kid. After one more stop. There is someone up on the Summit who has been waiting to hear that.''')
beat(13,(6,4),'Wake all twenty ancient Sleepers, and fill in every page of the field notes.','''N|Monolo stands at the edge of the Summit with one great hand on your shoulder. The whole valley is spread out below you.
MARROW|All my life I have written about that guardian, and it just let you pat it. I am not crying. It is windy.
DOT|Bodega is open late tonight. Block party on the corner, drums and all. Holt's boy is coming. He says he will play it loud.
OPAL|And little Brickit is back on my steps, baby. I scrubbed around him.
YOU|What about Odelia, and the others?
POPS|We buried Odelia beside your mother. I took flowers to all five. Nobody ought to be only the worst thing they ever did.
POPS|You know, there are still twenty old singers asleep under those ruins. I bet that they would love to be woken by the right tune.
N|Boom, says Drumlo, and the valley, which is not the least bit quiet, answers him.''')
beat(13,(7,20),'The story is complete. The song is yours. Thank you for playing Bodega Beasts!','''N|The twentieth Sleeper opens its eyes. For a moment, nobody breathes.
N|Then, from under the snow and the sand and the sea, all twenty begin to sing at once, and the mountains stand up a little straighter.
IFE|I have been a Grand Master for thirty years, and I have never heard the whole of it. Nobody alive has. Until you.
N|On a hill above Lanternport, the wind moves over two stones, side by side. It is flat on the high note. It sounds like laughing.
POPS|Well, @? You kept your promise. It is not one bit quiet.
YOU|Good. From the top?
N|Boom.''')
# The opening of a new game: 0 the radio, 1 Marrow's porch, 2 Wren arrives, 3 after the first battle.  '@' is the player's name.
XB=[[l.split('|',1) for l in t.strip().split('\n')] for t in ('''N|Springhollow, ten minutes before sunrise. In a dark kitchen, a radio switches itself on.
MARROW|Goooood morning, valley! You are listening to Marrow's Field Notes, on whatever number your dial is stuck on.
MARROW|The spring is warm, the grass is tall, and something ate my left slipper. If it was your beast, I would like the slipper back.
MARROW|Now, a birthday greeting. Somebody on Mill Lane is old enough today to open a certain cupboard. You know who you are.
MARROW|I have a fresh page here with your name on it. Well, almost. My pen ran dry. Remind me how you spell it?''',
'''N|Marrow's porch smells of coffee and wet fur. Three small beasts are having a tug of war with one slipper.
MARROW|They came in out of the storm last night. No tags, no manners, and now no slipper.
MARROW|Drumlo was your father's friend first. He always will be. You ought to have one who picks you.
MARROW|So sit down on the step, @. Do not grab. Just hold out your hand, and see who lets go of the slipper.''',
'''N|A bicycle bell. A bicycle. A crash. Forty newspapers go over the gate, and a kid in a yellow hat comes after them.
WREN|I am fine! Marrow, did the storm beasts wake up yet? Did I miss... oh. @ got here first. Of course.
MARROW|Good morning, Wren. There are two left, and one of them is eating the sports page.
WREN|That one! It reads! Everybody at Wren's News reads. All right, you are hired.
WREN|So, @. Paper route rules. New partners have to shake hands, and beasts shake hands by battling. Ready?''',
'''WREN|Ha! Did you see them go? Mine is brilliant. Yours is brilliant. We are doing that again when I have fewer papers.
WREN|Here is a headline for you. There is a man in a navy suit out by the meadow. He asked me what the pond costs.
MARROW|The pond? Nobody owns the pond. It is a pond.
WREN|That is what I said! He wrote it down. Anyway, I am late, and most of the news is in your hedge. Bye, @!
MARROW|A navy suit. Hm. @, take your two friends into the tall grass and make one more. Three heads are better than two.
MARROW|Then find me, and we will go and ask that man about our pond. Oh, and here comes the slipper. Most of it.''',
# Wren again: after two, five and eight dojo trophies, and once more as champion
'''N|A bell rings twice. A kid in a yellow hat skids to a stop with a camera, a notebook and one shoe.
WREN|@! Wren's News has gone up in the world. I have a camera now. It only takes pictures of my thumb.
WREN|I followed those navy suits for a week. They have a list. It has every pond in the valley on it, with a price next to each one.
YOU|What did you do?
WREN|I printed the list. On the front page. Next to the crossword. They were very upset about the crossword.
WREN|My partners have been carrying the Sunday edition uphill. You should see their legs. Come on, test them!''',
'''N|Somebody is asleep on a stack of newspapers. The stack says good morning before Wren does.
WREN|@. Hi. I am not hiding. I am resting quietly in a place nobody would look.
WREN|A very polite man offered to buy Wren's News. I said no. The next day, somebody had borrowed my printing press. All of it.
YOU|Are you giving up?
WREN|I have a potato, a knife and a lot of ink. That is a printing press. Page one says GIVE IT BACK.
WREN|I could use a win today. I am not going to let you give me one, though. So do not try it.''',
'''N|There is a paper on every doorstep in town. Wren is putting down the last one, very carefully, like an egg.
WREN|Look at that. Eleven towns, one morning. People read it out loud to each other, @. I heard them.
WREN|They used to say it was only a pond, or only a cave. Now they are asking who made the list.
YOU|You did that.
WREN|We did that. You keep winning, and I keep writing it down. But I have trained every night, and I am not here for a story.
WREN|I am here because I think I can beat you. Really beat you. No papers. No hat. All right, the hat stays.''',
'''N|A yellow hat waits at the end of the street. For once, there is no crash.
WREN|Champion @. I had a headline ready, and then I threw it away. It did not sound like you.
WREN|You remember the porch? Three wet beasts and one slipper. I got there late. I have thought about that a lot.
YOU|You got there.
WREN|I did. So here is my last question for the front page, and you cannot answer it with words.
WREN|Everything I have, against everything you have. Then we go and get breakfast. Ready?''')]
def wrap(t,w):
    t=t.replace('@','W'*10)
    n=0; r=1
    for x in t.split(' '):
        if n and n+1+len(x)>w: r+=1; n=len(x)
        else: n+=len(x)+(1 if n else 0)
    return r
bad=[(i,wrap(t,53),t) for i,b in enumerate(B) for w,t in b[3] if wrap(t,53)>3]
assert not bad,bad
for b in XB:
    for w,t in b: assert wrap(t,53)<=3 and all(32<=ord(c)<127 for c in t),t
for b in B: assert wrap(b[2],56)<=2,b[2]; assert all(32<=ord(c)<127 for w,t in b[3] for c in t)
for c in CH: assert wrap(c[2],54)<=6,(c[1],wrap(c[2],54))
ST_=[];SW=[];BF=[]
for b in B: BF.append(len(ST_)); ST_+=[t for w,t in b[3]]; SW+=[WHO[w] for w,t in b[3]]
BF.append(len(ST_))
PIC={0:(0,0,7),12:(1,0,6),15:(2,3,6),17:(3,1,7),18:(4,1,9),19:(5,1,2),23:(6,2,6),24:(6,0,5),25:(7,0,7),26:(8,0,2)}  # beat: painting, first line, last line
SPIC=[PIC[b][0] if b in PIC and PIC[b][1]<=k<=PIC[b][2] else -1 for b,q in enumerate(B) for k in range(len(q[3]))]; SPIC[-1]=8
XF=[]
for b in XB: XF.append(len(ST_)); ST_+=[t for w,t in b]; SW+=[WHO[w] for w,t in b]; SPIC+=[-1]*len(b)
XF.append(len(ST_))
TABLES=dict(XFirst=XF,SPic=SPIC,STxt=ST_,SWho=SW,SNam=[NAME[w] for w in SW],BFirst=BF,BChap=[b[0] for b in B],BKind=[b[1][0] for b in B],BArg=[b[1][1] for b in B],BAlt=[b[1][2] for b in B],BGoal=[b[2] for b in B],CNum=[c[0] for c in CH],CTit=[c[1] for c in CH],CSum=[c[2] for c in CH])
if __name__=='__main__': print(len(B),'scenes',len(ST_),'lines',sum(len(t.split()) for t in ST_),'words')
