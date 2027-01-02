"""seriespics.py: the owner's second picture list (200 scenes of the new series) -> plan/pictures-200.txt and plan/pictures-map.json. A series script that uses one of these lines as its scene gets that picture."""
import json,os,sys;sys.path.insert(0,os.path.dirname(__file__))
import scenes,pictodo;R=scenes.R
L1={
'fintech':('sm','''small tea shop on a street corner at sunrise, steam rising from a brass boiler, one proud owner
the same kind of tea shop cut like a cake into many equal glowing slices
hundred hands from all sides each placing one coin on a round table
farmer, shop owner, teacher and driver standing in one row, each holding one coin
strong glass bridge between a piggy bank on one side and a factory on the other
river of gold coins splitting into five small canals that water five green fields
referee with a whistle standing between two market stalls, calm and fair
huge magnifying glass over a quiet market street seen from above
two friends at a table, one receives a slice of cake, the other receives a folded paper with a red seal
bakery with two doors, one golden and one silver, both open
old house with a small price tag and a treasure chest glowing under its floor
antique lamp on a balance scale against a pile of coins
doctor's stethoscope resting on a small model of a factory
footprints on wet sand leading over small hills and valleys, seen from the side
mango tree with five years of harvest baskets in a row, each basket a little smaller
two identical houses side by side, one with a big price tag, one with a small price tag
basket of apples with one apple cut open to show the seeds inside
roller coaster made of wood climbing over green hills at golden hour
calm boat on a still lake beside another boat on high waves
banyan tree with one thick trunk and many hanging roots, coins shining among the roots
lender handing a small bundle of notes to a shop owner, both smiling, sealed paper on the table
safe box with ten small drawers, one drawer open with warm light
hourglass in which the sand turns into coins while it falls
seed, sapling, small tree and big tree in one row on rich soil
see-saw in a playground, a coin stack on one end and a round clock on the other, perfectly level
butterfly coming out of a cocoon made of banknotes without any print
egg basket on a bicycle carrier beside three smaller baskets on three bicycles
thali plate with rice, vegetables, curd and sweet in separate bowls, seen from above
new shop on opening day with a red ribbon and a crowd waiting outside
long queue of people in front of one small counter with a green light
old shop and new shop facing each other across the same road
auction hall with raised hands and a wooden hammer in the air
thick closed book with a brass lock lying on a wooden desk, key beside it
lottery drum made of glass full of plain coloured balls, one ball falling out
empty stage with curtain opening and bright light coming from behind
big brass bell with a rope in a marble hall, hand about to ring it
family at a dining table, each getting one extra sweet from the father
closed door meeting room seen through frosted glass, five silhouettes around a table
busy fish market in the early morning, buyers and sellers bargaining
two keys crossing each other above a small steel locker
three connected rooms, a bank counter, a locker room and a market counter, seen from above without walls
taxi driver waiting at a red signal, empty road ahead, patient face
fruit seller weighing tomatoes exactly on an old iron scale
long restaurant bill curling down from a table, a tiny plate of food beside it, paper blank
parcel moving on a conveyor belt from one pair of hands to another
umbrella over a stack of coins while heavy rain falls around it
heavy iron gate closing slowly in front of a rushing crowd of arrows
weather vane on a roof turning fast before a storm
farmer and trader shaking hands in a green paddy field months before the harvest
locked box with two people holding one key each, sunset behind them'''),
'vazhi':('kural','''girl of ten with two plaits writing with one finger in river sand, old sculptor beside her
old sculptor with white beard carving a tall granite wall, stone dust in golden light
seed splitting open under the soil with the first tiny root, warm light from above
mother holding her small daughter on a hilltop at sunrise, seen from behind
young man asleep over a pile of palm leaf books, lamp burning low
the same young man helping an old woman cross a flooded village path
teacher under a neem tree with five children sitting on the ground around him
broken pot and a new pot on a potter's shelf, morning light
husband and wife sitting back to back on a house step, both silent, evening
ripe mango and a green mango held out on two open palms
small boy placing jasmine flowers quietly beside his angry father
whole family laughing together around a banana leaf meal
village crowd whispering from ear to ear in a long curved line
old woman holding a lamp close to a stranger's face at night, calm and curious
farmer testing a grain of rice between his fingers before buying the sack
two roads at a banyan tree, one bright, one in fog, traveller thinking
father standing alone behind a pillar wiping his eyes at his daughter's wedding
big rough hand of a farmer holding the tiny hand of a baby
locked wooden door with warm light and water leaking from under it
father carrying his grown son on his back through knee deep rain water
stranger with a lantern knocking at a hut door in heavy midnight rain
bullock cart stuck in mud, one man pushing from behind in the dark
man giving his only blanket to an old traveller beside a dying fire
single oil lamp against an endless dark field
burn mark on a man's forearm healing, while he stares at the sea
two brothers standing on two ends of a long empty bridge
broken mirror on the floor showing two faces, old wooden house
old man planting a small tree beside a dry cracked pond
small cloth shop with closed shutters and dust, owner sitting on the step
the same owner carrying a bundle of cloth on his head from village to village at dawn
blistered hands weaving red cloth on a handloom, very near
cloth shop full of people and lamps at a festival night
man slipping on a rocky hill path, a friend's hand catching his wrist
two old friends sharing one cup of buttermilk under a palm tree
boat with two rowers fighting a strong river together
fallen cloth in a crowd, a hand reaching down in the same moment to lift it
village postman running through a paddy field with a letter, smiling
old mother at the window hearing good news, hands together, tears of joy
school on a hill with children lifting a young man on their shoulders
empty cradle of long ago beside a grown son's sandals at the same door
arrow already flown from the bow, archer with regret on his face
closed mouth of a stone statue covered with soft moss, rain drops
young woman turning away from an argument and looking at the calm sea
pot of boiling milk just before it spills, hand taking away the firewood
merchant with a palm leaf contract and stylus, hesitating before writing
chess like board game drawn on a temple floor, old king thinking over one piece
bridge builder measuring a gorge with a long rope before the first stone
sunrise over a finished stone bridge with people walking across'''),
'kalam':('space','''quiet village at night, a tiny bright point crossing the stars, people looking up
old radio set on a wooden table in a dark room, one warm dial light, a man listening closely
huge rocket standing in fog at night, seen from very far below, one warm lamp at its foot
small stray dog sitting alone on a snowy street, steam from its breath, distant street lamp
small round window seen from inside a dark capsule, blue earth light falling on empty straps
glowing ring of light around the dark earth, seen from far away
farm field at dawn with an orange parachute coming down, two farmers standing still
empty white space helmet on a wooden chair, dust in a single ray of light
woman's silhouette with a parachute bag walking on a wide empty field at sunset
single astronaut floating on a thin line above the curved blue earth
inflated glove gripping a round hatch edge, very near, sun behind
three empty chairs in a dark room with one lamp above them
burnt metal door lying open in a dark hall, thin smoke, no people
tangled parachute lines falling through clouds at dusk
small group of men with hats off standing silent in a steppe at night
grey dusty plain of the moon with long shadows and a black sky, no machine
single boot print in grey moon dust, low side light
family around an old television at night, blue light on their faces
damaged silver cylinder drifting in the dark with a cloud of frost
three hands on a cold metal wall, breath visible, one small lamp
capsule under three big parachutes over a calm ocean at sunrise
closed hatch covered with frost, silence, one small red light
long empty corridor with three candles on the floor
burning yellow sky over cracked glowing rocks, thick clouds, heavy air
metal sphere glowing red while it falls through thick yellow clouds
bullock cart on a country road carrying a large wrapped round object, morning fog
church near a palm beach at dusk, a thin white smoke trail rising behind it
tiny lonely probe shape far away with a small faint sun behind it
golden disc floating in black space reflecting a distant star
night sky seen from a desert with one faint straight signal line to the ground
engineer alone in an empty control room, head in hands, all screens dark
the same kind of control room full of people with raised arms, warm light
young pilot looking up at the sky from a village well, evening
white smoke cloud splitting into two trails in a clear blue sky, crowd looking up seen from behind
classroom of children looking at an empty teacher's chair, morning light
blurred stars on one half and sharp stars on the other half of one sky
giant mirror in a dark hall with one tiny worker in front of it
house floating above the clouds, built from simple metal rooms, sunrise
six hands from different sides joining one metal ring in space
streak of fire crossing a dark blue morning sky over a small town
empty runway at dawn with waiting people far away, seen from behind
dark moon crater with a thin glint of blue ice at its bottom
small red planet seen through the round window of a dark room
mother in a silk saree watching a wall of light with folded hands, seen from behind
broken silver pieces on a grey crater floor, long silence
soft dust cloud rising from a grey plain, first sunlight on it
honeycomb of golden mirrors unfolding in deep black space
huge calm sun filling half the sky, one tiny dark dot in front of it
phone in a hand on a lost forest road at night, thin light lines coming down from the sky
countless tiny metal pieces shining around the dark earth like a swarm'''),
'nattu':('ard','''small blue circuit board without any print on a clean yellow table, a child's hand beside it
street lamp cut open to show the sensor, circuit and light inside
human brain on one side and a small green circuit board on the other, connected by coloured wires
row of blue, red and green LED lamps glowing on a white board, very near
burnt out LED with a tiny wisp of smoke beside a healthy glowing one
water pipe with a narrow part in the middle, water flowing slower after it, cutaway
three transparent boxes with lids, holding a ball, a key and a leaf
finger pressing a big red push button, spring visible inside, cutaway
railway track switch sending a small train to one of two tracks
small traffic signal model at a toy crossing with three lit lamps and toy cars
eye of an owl beside a round light sensor, both very near
room with glowing warm and cold air streams in red and blue, a thermometer shape without print
bat flying in a dark blue cave, sound rings coming back from the wall
parked car seen from the side with soft wave rings between its back and a wall
burglar shadow at a garden gate at night, small lamp switching on above the gate
dry cracked soil with a drooping plant beside wet dark soil with a healthy plant, cut into the ground
small motor cut open to show gears, magnet and copper coil in strong colours
robot arm made of simple parts turning to exact angles over a mint table
dustbin with the lid opening by itself in front of a waving hand
phone sending soft blue rings to a small lamp on a table
small three wheel robot following a black curved line on a white floor, seen from above
greenhouse with drip pipes, sensor sticks in the soil and a small fan, cutaway
door slightly open with a tiny magnet sensor glowing on its frame
home made from paper with every room lit in a different colour, tiny wires visible
weather station on a roof with turning cups and a small solar panel, bright sky
snake of coloured blocks repeating the same pattern around a table
raspberry red circuit board beside a small camera lens looking at a toy car'''),
'gtc':('data','''small Tamil grocery shop at night with a glowing open notebook on the counter
messy pile of paper slips turning into a neat glowing grid of blocks
detective magnifying glass over glowing coloured cubes on a dark floor
three glass jars with round, square and star shaped glowing tokens
dirty cubes going into a washing tunnel of light and coming out clean
tall tower of glowing blocks with a smaller tower and a medium tower beside it
two gates of light, green and red, glowing balls choosing one gate
hand picking the one right key from a wall of hundred glowing keys
huge heap of grains flowing into twelve neat glowing bowls
four glowing shapes on a table, bars, a ring, a rising line and dots, no print
laptop in a dark shop showing only coloured bars and rings, shop owner smiling
library of glowing drawers, one drawer sliding out by itself
robot librarian handing exactly one glowing book to a shop owner
ten glowing stones lined up from the largest to the smallest
marbles of many colours rolling into bowls of the same colour
two puzzle pieces of light joining above a counter
box inside a box inside a box, each one open and glowing
ladder of light with a small figure on every step
empty chair at a busy tea shop counter with a soft spotlight on it
five people of very different height standing in one row with one level line of light above them
calm pond beside a pond with high waves, both glowing at night
dark umbrella market stall in rain, many umbrellas being sold
dice of glass rolling on a dark table with sparks
two identical shop fronts side by side, one lit green, one lit blue, people choosing
phone outside in a bus at night showing coloured bars, small lit shop far away in the window'''),
}
L2={
'fintech':('tr','''fisherman reading the waves from a rock before pushing his boat out
candle factory with long and short wax candles hanging in rows, some green, some red
three stone steps going up a hill, one person resting on the middle step
rubber ball bouncing between a glass floor and a glass ceiling
two roads crossing high above a valley, one wide and slow, one narrow and fast
car dashboard with two plain dials lit in green and red, night road ahead
pendulum of polished brass swinging over a dark marble table
man climbing a rope with safety belt tied to a strong ring
trapdoor open in front of a shining gold coin on the floor
early morning vegetable market lit by lamps, first buyers running in
quiet market at noon, sellers sleeping beside full baskets
evening market closing, shutters half down, last buyers hurrying
balloon rising fast beside a boy holding the thread tightly
mountain path with a broken bridge and a warning rope across it
bull made of polished bronze on a green marble floor
bear made of dark steel on a red marble floor
flat calm lake between two hills, a paper boat standing still
double peak mountain seen from far at dawn
bowl shaped valley filled with morning mist
kite pulled tight by the wind with a strong string
chess board in the middle of a game, one hand lifting a knight
fire bucket and sand hanging on a wall beside a small flame
gambler's table with scattered plain cards, empty chair, one cold lamp
farmer checking the sky, one hand on an empty sack
notebook with pencil, tea glass and glasses on a clean desk at dawn
person staring tired at a bright screen in a dark room at night
small boat tied to a big ship with a thin rope in a storm
crowd running in one direction, one calm person walking the other way
stopwatch without numbers lying on a pile of coins
traffic circle from above with cars going in and out
tightrope walker with a long pole over a city street
fishing net with big holes, small fish escaping
water tank with one small leak, coins falling out with the drops
ladder leaning on the wrong wall, garden behind it
toll gate where each car leaves one coin
empty wallet lying open on a wooden floor in window light
three closed boxes in a row, one of them slightly open with light
old man teaching a boy to fly a kite on a terrace
rain coat, umbrella and boots standing ready beside a door
weighing one apple against one apple, perfectly equal
train leaving a platform while a man decides not to run
shop owner counting only the profit tray, another tray full of bills beside it
long straight rail track with small green plants growing between
magnet pulling coins from two sides of a table
calm person closing a laptop and watering a plant'''),
'wallet':('wl','''coffee cup, a house key and one coin in a row on a white table
young woman opening an empty fridge in a small city flat at night
paper plane flying out of a pile of envelopes
glass jar with coins on a kitchen shelf in morning light
subway platform with one person walking against the crowd
credit card shaped plain blue slab cut by big scissors
snowball rolling down a white hill and growing
two apartment windows at night, one busy, one calm
skyscraper street seen from the ground with a glass sky
farmer's market with pumpkins and a blue scooter
old wooden lemonade stand with a proud child
three piggy banks of different size on a pastel shelf
umbrella over a small model house in light rain
grocery cart seen from above with few items
moving boxes in an empty bright room, one plant
couple at a kitchen table with a calculator without numbers and papers
hand planting a coin in a flower pot
long escalator going up into bright light
phone lying face down beside a sleeping person at dawn
toolbox open on a garage floor, every tool in its place
ice cube melting on a warm coin
domino row falling, one hand stopping it
two roads in autumn forest, one paved, one wild
old couple dancing in a small garden at golden hour
airport window with a small suitcase and a red passport sized plain booklet'''),
'vazhi':('vk2','''first drop of rain falling on cracked red earth, seen very near, grey morning
heavy blue monsoon clouds over green paddy, farmers looking up with joy
dry river bed at white noon, one thin cow
full lake with lotus at pale dawn, mist over the water
deep blue sea under rain clouds drinking up the water
plough standing unused on dry land at noon
village pond filling in strong rain, children dancing under palm leaves
offering plates standing empty before a closed stone shrine in hot white light
single blade of green grass with one rain drop, dark green background
woman sharing water from a clay pot with a traveller in hard noon light
wise old man sitting alone on a rock at blue night, stars above
man laying down a heavy sack at the edge of a forest in green shade
five horses held by one calm charioteer, dust and morning light
elephant led by a small goad through a teak forest
hand letting go of a handful of sand in the wind
small boat crossing a wide dark river by moonlight
monk in simple cloth giving his shade umbrella to a child
fire in a forest clearing at night, one man calm beside it
old tree with deep roots on a stormy hill, grey sky
clean mountain spring over smooth stones in cool green light
boy helping an ant cross a puddle with a leaf, very near
woman lighting a lamp in a dark house at blue dusk
two neighbours repairing one fence together on a cloudy day
straight palm tree beside a bent one, clear blue sky
farmer returning a lost bag to a merchant on a busy noon road
well in a courtyard from above, blue sky mirrored in the water
mother teaching a girl to measure rice honestly at a shop
garden with jasmine in full moonlight
king in simple dress walking at night through his sleeping town
ruler listening to an old woman in a wide stone hall with cool light from the side
poet in torn cloth walking a hot white road with a small harp
poet and king eating from one leaf in a cool pillared hall
war drum hanging silent in a grey morning camp
mother looking over a wide battlefield in mist, seen from behind, no wounds
young warrior leaving home at blue dawn, his mother tying his cloth
hill chief giving his own shawl to a shivering peacock in rain
hill chief giving his chariot to a climbing jasmine plant in a green forest
chief with a rare green fruit in his palm, giving it to an old poetess
harbour with great wooden ships at bright noon, spice sacks and foreign traders
night street of an old port town with hundreds of small oil lamps
stone anicut across a wide river, white water, blue sky
potter's wheel turning, hands wet with clay, cool window light
iron smith beating a blade, sparks in the dark
pearl diver under clear green water
salt makers on white salt pans under a pale sky
shepherd playing a flute on a green hill after rain
honey gatherer on a cliff with a rope, morning mist
woman weaving a flower chain very near, white and green
palm leaf book open on a wooden stand in a dark room with one sunbeam
wide paddy land from high above like a green and gold carpet'''),
'nattu':('esp','''small black wifi chip board beside a grain of rice on a yellow table
house cut open with soft blue radio rings passing through its walls
phone, router and lamp joined by three soft blue rings
two small chip boards talking across a green field with radio rings
tiny satellite above, a car below with a small box under its seat, soft beam between them
four satellites around a round globe of plain blue water and clouds, four beams meeting in one point
bicycle cut open to show a tracker box inside the frame tube
luggage bag cut open with a small round tag glowing inside
school bag with a hidden small tag, soft green ring around it
dog with a light collar box in a sunny park, soft ring around it
key ring tag cut open to show battery and chip
small computer board in a clear case beside a screen and a keyboard without letters
home server box cut open with two disks and a small fan
farm with soil sensor, small mast and water pump joined by soft dotted light
long range radio mast on a hill over many small huts
bluetooth speaker cut open to show cone, magnet and battery
smart watch in layers floating apart, one above the other
fingerprint lock cut open to show the sensor and bolt
washing room with a small sensor ring clipped on the tap pipe
water tank cut open with a level sensor and a small lamp
fish tank with a small feeding machine above
3D printer building a small red box, seen from the front
bare circuit board with copper lines being etched in a tray
soldering iron tip touching a silver joint, very near, smoke
circuit board in five layers floating apart
small plastic case in two halves with board and battery between
table of thirty small parts laid out in perfect order, from above
humanoid robot hand cut open to show cords and motors
robot dog standing on a mint floor, legs cut open to show motors
balancing robot on two wheels, inside visible
robot vacuum from below with brushes and wheels in bright colours
drone with four rotors in parts floating around its frame
camera eye sorting red and green tomatoes on a belt
robot arm placing small boxes in a tray
conveyor belt with a gate that pushes one box aside
joystick cut open to show two small turning parts
sound wave entering a microphone and becoming a line of light
battery pack of four cells cut open in red, green and grey
solar panel, charging board, battery and lamp in one row joined by wires
motor driver board between a battery and two wheels
electronics street market with trays full of parts, seen from above
big cargo ship cut open full of coloured boxes
parcel opened on a table with small boards in foam
young man and woman packing small finished gadgets into plain boxes
small workshop room with bench, lamp and parts drawers on the wall
tiny shop window with five home made gadgets on stands
customer testing a small gadget at a stall at a fair
magnifier over a tiny burnt part on a green board
multimeter without numbers with two probes touching a battery
rain falling on a sealed clear box with a dry circuit inside'''),
'gtc':('ai','''friendly small robot sorting glowing books in a dark library
two snakes of light forming one friendly loop
glowing cable going from a shop counter to a tall server tower
row of empty glowing chairs in an invisible queue before a counter
chef robot following a glowing recipe ribbon
box with an in slot and an out slot, cubes entering grey and leaving green
shelf of glass boxes, each with one glowing object inside
train of glowing wagons, each carrying one cube
fork in a glowing path with a small gate that decides
carousel with the same glowing horse passing again and again
lock with a glowing keyhole in front of a dark tower
mask lying on a desk beside a phone, cold light
fishing hook with a glowing envelope hanging in front of a phone
shield of glass over a family sitting with their phones
parcel delivered by a small drone to a shop door at night
open window of light above a laptop, a second laptop far away showing the same colour
hands drawing glowing boxes in the air for an app screen
phone standing like a shop with a tiny door open
bridge made of light between a phone and a small shop
small bell glowing above a phone in a dark bedroom
barista and robot making tea side by side in a violet tea stall
girl teaching a small robot with coloured blocks
stacked glass floors of a building with data cubes moving in a lift
long glowing thread joining ten small shops in a dark street from above
broken glowing chain with one link being repaired
toolbox open with glowing tools floating out
old paper ledger turning into a glowing tablet
telescope on a shop roof looking at a glowing graph shaped mountain
woman choosing one of three glowing doors in a dark hall
sunrise over a laptop on a terrace, violet sky, green plants'''),
}
NO=int(sys.argv[1]) if len(sys.argv)>1 else 2;L=L1 if NO==1 else L2;OUT='/plan/pictures-'+('200' if NO==1 else '400')+'.txt'
M=json.load(open(R+'/plan/pictures-map.json'));O=[];seen=set(M.values())
for c,(s,t) in L.items():
    for i,p in enumerate(t.strip().split('\n'),1):
        h=scenes.hid(c,p);k=f'{c}_{s}_{i:02d}';assert M.get(k)==h or h not in seen,(k,p);seen.add(h);M[k]=h;O.append((c,k,p))
assert len(O)==200,len(O)
json.dump(M,open(R+'/plan/pictures-map.json','w'),indent=0)
S=dict(pictodo.STYLE);S['kalam']=S['kalam']+' The main thing must still be clearly visible on a phone.';S['fintech']='STYLE MONEY: premium, professional finance picture. Realistic glossy 3D, soft studio light, deep navy, emerald, white and a little gold; another main colour in every picture. Indian people, normal faces, neatly dressed. Never anyone who looks like a presenter, doctor or expert speaking to the camera.'
S['wallet']='STYLE WALLET: bright clean modern picture, photo like, white and pale pastel rooms or streets, one strong blue accent, soft daylight. People of many countries.';S['vazhi']=S['vazhi'].replace(', sunset gold, maroon and leaf green','').replace(', adults','')+' IMPORTANT: NOT every picture at sunset. Use the light that the line names (grey rain, white noon, blue dawn, moonlight, green forest shade). Only a few people, one clear main thing, other background each time.'
H=['200 SCENE PICTURES FOR THE NEW SERIES (16:9, 1280x720 or larger, JPG). File name = the name at the start of the line + .jpg','For every line: draw what the line says, in the style of its channel (first word of the name). NO text, letters, numbers, logos or watermarks anywhere, also not on papers, screens, coins, notes, clocks or boards. No maps, flags or state emblems. No real or famous persons, no real company or space agency marks. The whole picture is filled, no frame. Every picture different in angle, distance, light and colour: some very near, some far, some from above, some from below. Do not put a temple tower into every picture. A person who is named twice in neighbouring lines ("the same") looks the same.','']+[S[c] for c in L]+['']
open(R+OUT,'w').write('\n'.join(H)+'\n'.join(f'{i}. {k} | {p}' for i,(c,k,p) in enumerate(O,1 if NO==1 else 201))+'\n');print(len(O),O[0],O[-1])
