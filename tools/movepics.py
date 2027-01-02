"""movepics.py: the owner's third picture list (3 Jan 01:54): 500 pictures for one night -> plan/pictures-500.txt. First the 52 missing ones of the earlier lists, then 112 MOVING scenes of 4 pictures each (a b c d: same camera, only the action goes on). The engine joins a-b-c-d to a short moving clip. Names go into plan/pictures-map.json."""
import json,os,sys,re;sys.path.insert(0,os.path.dirname(__file__))
import scenes;R=scenes.R
# scene that never changes | a | b | c | d
T={
'kalam':'''tiny glowing point in endless black space | point only, size of a grain | point bursting into a small white fire ball | fire ball filling half the picture with sparks flying out | thin cloud of cooling sparks filling the whole picture
dark space with a wide thin gas cloud | cloud spread flat and dim | cloud drawing together in the middle | small red glowing core in a turning disc | bright young star shining out of the cloud
flat disc of dust around a young sun | fine dust only | small stones clumping | ten rocky balls on clear paths | a few round planets on clean rings
young earth of glowing lava and a smaller planet | smaller planet far away | both nearly touching | huge bright crash with flying pieces | ring of pieces around the earth, a small moon forming
bare dark rock under heavy clouds | dry rock | first raindrops and steam | water standing in the hollows | wide ocean with one rock left
spiral galaxy seen from above at a slant | arms pointing to the left | galaxy turned a little | turned more | turned half round
black hole with a glowing ring and one orange star near it | star round and whole | star pulled long like an egg | stream of gas flowing into the ring | star nearly gone, ring very bright
rocket on a night launch pad in fog | rocket dark and still | first fire under the engines | rocket just above the pad on a pillar of fire | rocket high, lit smoke filling the ground
rocket flying high above the curved earth | both stages joined | small gap between the stages | lower stage falling back | upper stage engine lit alone
closed grey satellite above the night side of the earth | both solar wings folded | wings half open | wings fully open | wings open and dish turned to the earth
spider shaped lander above a grey moon plain, long shadows | lander high with a small flame | lower, dust starting to move | just above the ground in a dust cloud | standing still, dust settled
six wheeled rover beside a lander ramp on red sand | rover on the top of the ramp | rover in the middle of the ramp | front wheels on the sand | rover away from the ramp, tracks behind it
astronaut boot above grey moon dust, very near | boot in the air | boot touching the dust | boot pressed in | boot lifted, clear print left
moon passing before the sun, dark sky | full sun | one third covered | thin bright crescent | black disc with a white glowing crown
full moon above a dark palm skyline | full bright moon | shadow covering a third | shadow covering two thirds | whole moon copper red
long icy comet far from a small sun | dark ice ball without tail | faint short tail | long tail | huge bright double tail
night sky over a lonely hut on a hill | many still stars | one shooting star on the left | shooting star in the middle with a long trail | trail fading, hut lit for a moment
huge stone doorway closed with a slab in a desert valley | slab closed | thin line of light at the edge | slab half aside | open, one lamp lit stair going down
city street of an old Roman town below a mountain, evening | quiet street, thin smoke on the mountain | tall dark cloud above the mountain | ash falling on the roofs, lamps lit | street half buried in grey ash
old wooden ship on a dark sea | calm water, ship upright | high waves, ship leaning | fog covering half the ship | fog only, one lamp glowing
deep sea submarine with one lamp | lamp lighting empty water | faint shape below | part of a sunken wreck in the light | whole wreck bow lit, submarine tiny
sand dune over a buried temple front | only sand and one stone tip | sand blown away from the top | half of the pillars free | whole front free, tiny man with a lamp
frozen lake between snow mountains | white snow cover | dark ice showing | thin cracks across the ice | open blue black water at the edge
radio dish in a desert at night | dish pointing at the horizon | dish half raised | dish pointing up | dish pointing up, one star brighter than all''',
'nattu':'''cutaway of one engine cylinder with valves, piston and crank | inlet valve open, piston going down, blue mist entering | both valves closed, piston at the top, mist pressed | bright spark fire above the piston, piston pushed down | outlet valve open, piston rising, grey smoke leaving
cutaway of a four blade turbine and generator in a dam | gate closed, turbine still | gate opening, first water | turbine turning in full water | generator coil glowing, lamp beside it lit
cutaway of a bridge pier being built in a river | steel ring wall standing in the water | water pumped out of the ring | steel bars and concrete rising inside | ring removed, finished pier in the river
side view of a tower crane and a building | two floors | five floors | nine floors, crane higher | twelve floors with glass, crane taken away
cutaway of the ground with a drilling machine for a bore well | drill above the soil | drill in brown soil | drill in grey rock | drill reaching blue water, water rising in the pipe
cutaway of a tunnel boring machine in rock | machine at the rock face | wheel cutting, stones on the belt | ring of concrete pieces being set behind it | long finished round tunnel behind it
plastic bottle mould cut open | warm short plastic tube hanging in the mould | mould closed around it | air blowing the tube wider | mould open, finished clear bottle
glass blower's pipe with hot glass | small orange drop | round bubble | long bubble in a mould | clear finished jar
pencil shown in cut layers on a clean table | grooved wood plate | black lead sticks laid in the grooves | second wood plate glued on top | six finished pencils cut free
red pen ball point, extreme near cut | ball dry and still on paper | ball turning, ink coming down | thin blue line starting | long blue line behind the pen
lock cylinder cut open with five pins | no key, pins at different heights | key halfway in | key fully in, pins in one line | cylinder turned with the key
zip fastener very near | open teeth | slider at the bottom, few teeth joined | half closed | fully closed
pressure cooker cut open with rice and water | cold water, still | small bubbles | strong boiling, steam pressing up | whistle lifted, steam jet
refrigerator cut open from the side with pipes | all pipes grey | blue cold gas in the inner pipes | red warm gas in the back pipes | whole loop coloured, frost inside
microwave oven cut open with a bowl of soup | dark, cold soup | waves entering the oven | soup steaming, waves everywhere | bowl hot, steam thick
fan motor opened with copper coils | blades still | blades starting, slight blur | fast blur | full round blur, air lines going forward
aeroplane wing cut from the side in an air stream | level wing, smooth lines | wing tilted a little, lines bent | wing lifted higher | wing high, strong lines below
aeroplane wheel under the body | wheel folded inside, doors closed | doors open | leg half down | leg fully down and locked
ship lock with two gates and a boat | boat low, both gates closed | water rising half | water full, boat high | front gate open, boat leaving
small blue circuit board with a red lamp on a clean table | parts lying apart | lamp in the white wiring board | red and black wires joined | lamp shining
robot arm above a table with one yellow cube | arm up, gripper open | arm down beside the cube | gripper holding the cube | arm up with the cube on the other side
small two wheel robot before a wall with a sensor | robot far from the wall | robot near, waves touching the wall | robot turning left | robot driving away
3D printer with a small house model | empty plate | first thin layers | walls half high | finished house with roof
green circuit board in a clean workshop | bare board | tiny chips placed | board in an orange oven glow | finished board with a green light
plant pot with a moisture sensor and a small pump | dry cracked soil, leaves down | sensor lamp red, pump starting | water flowing on the soil | wet soil, leaves up
garage door with a small motor | closed | open a quarter | open half | fully open, car inside
solar panel on a small roof with a battery and lamp | dawn, battery empty | morning sun, battery a quarter full | noon, battery full | night, lamp lit from the battery
paddy thresher cut open | bundle of paddy at the mouth | drum turning, grains loosening | grains falling down, straw going out | full sack of clean grain''',
'vazhi':'''palm leaf and iron writing needle in a hand, near, white noon light | empty leaf | hand pressing the first scratch | half the leaf scratched with plain lines | lamp black rubbed in, lines dark
seed in brown forest soil, side view, green shade | seed resting | small root down | two leaves above the soil | young plant a hand high
stone wall and an old sculptor, blue dawn | rough stone | outline of an elephant scratched | elephant half carved | finished stone elephant
clay on a potter's wheel, soft morning light | round lump | hands opening the lump | tall wet pot | finished pot with a wide mouth
harbour of old Puhar with a wooden sailing ship, white noon | ship far at sea | ship near with full sails | ship at the quay, sails down | men carrying sacks and horses down
river in grey rain with a stone dam of a Chola king | river wild and brown | men laying big stones | dam half across the river | calm water led into green fields
old village lamp at night, near | dark wick, hand with a small flame | wick just lit | flame tall, wall lit | many lamps lit behind it
woman of old times drawing rice flour pattern on wet ground, blue dawn | clean ground | dots only | half of the lines drawn | full flower pattern
bronze casting in a small workshop | wax figure of a deer | clay mould around it | glowing metal poured in | shining bronze deer, broken clay around it
king on a horse before a palace gate, morning mist | gate closed | gate half open | horse in the gate | horse outside, people bowing with joined hands
poor poet before a king's hall, grey rain | poet alone outside at the door | king standing up from his seat | king walking to him | king offering him his own seat
chariot and a jasmine creeper without support in a forest | creeper lying on the ground, chariot far | chariot stopped beside it | chieftain lifting the creeper | creeper growing over the empty chariot
hill chieftain and a shivering peacock in cold mist | peacock shivering on a rock | chieftain stopping | chieftain taking off his shawl | shawl around the peacock
mother and small boy under a neem tree, noon shade | boy crying with a broken toy cart | mother kneeling beside him | both mending the wheel | boy pulling the cart, laughing
farmer with two bulls in a muddy field, grey morning | untouched wet field | first furrow | half the field ploughed | whole field in even furrows
women planting paddy in a row, white noon | empty water field | first row planted | half the field planted | whole field green
old well with a leather bucket and two bulls | bucket above the well | bucket deep in the well | full bucket rising | water pouring into the channel
temple tank in moonlight | still water, moon reflected | one leaf falling | rings spreading on the water | water still again, leaf floating
loom with a weaver's hands, soft window light | bare threads | a hand wide of cloth | half a sari with a red border | finished sari folded
seven old hill tribe drummers around a fire, moonlight | small fire, drums on the ground | fire higher, drums lifted | hands in the air | big fire, people dancing in a ring''',
'fintech':'''small tea shop on a street corner | one tea glass, one customer | five customers | a queue | second shop open beside it
clear glass jar on a wooden desk | one coin | a quarter full | half full | full, small green plant growing out of the coins
round cake on a marble table seen from a slant | whole cake | cut into ten equal slices | one slice lifted | one slice on a plate before a smiling woman
balance scale with a gold coin and a stone | coin side up | moving down | level | coin side down
seed in a pot beside a window | bare soil | small plant | bush | small tree with gold leaves
three baskets and a heap of eggs | all eggs in one basket | a few in the second basket | eggs in two baskets | eggs equally in three baskets
candle shaped glass bar of green light on a dark table | short bar | bar growing up | tall bar | tall bar with a thin light line above and below it
row of five glass bars on a dark table | all low | first two rising | four rising like a stair | last one falling and red
ball between a glass floor and a glass ceiling | ball on the floor | ball in the middle going up | ball touching the ceiling | ball breaking through the ceiling with splinters
river of coins with a small gate | gate closed, coins waiting | gate a little open | coins flowing in one stream | stream divided into three bowls
small boat with a family on a calm lake | blue sky | dark clouds | high waves, family holding the life belts | sun again, all safe
umbrella and a stack of coins in the rain | dry stack, umbrella closed | first drops, umbrella opening | heavy rain, stack dry under it | rain over, stack shining
two runners on a hill path, one slow and steady | fast one far ahead | fast one sitting tired | slow one passing | slow one at the top with a flag without print
locker with a round door | closed | wheel turned | half open, warm light | open, papers without print and a small gold bar
snow ball rolling down a hill of white coins | tiny ball at the top | fist size | as high as a child | as high as a house at the bottom
old wall clock without numbers and a coin stack | one coin, morning light | ten coins, noon light | forty coins, evening light | hundred coins, night lamp
house built of clear blocks by a young couple | empty ground | floor and two walls | roof set | lit house with a garden
leaking bucket under a tap | full bucket with one small hole | water half gone | hand closing the hole with a cork | bucket full again''',
'gtc':'''small shop with a laptop on the counter at night | paper bills in a messy heap | bills lifting into the air | bills turning into glowing cards | clean counter, glowing grid above the laptop
phone with a small bell of light | dark phone | bell appearing small | bell big and glowing | bell with three small hearts of light flying out
letter of light going from a phone to a tower | letter at the phone | letter in the air | letter at the tower | answer letter of green light coming back
small friendly robot with a heap of boxes | heap on the floor | robot lifting the first box | half the boxes on shelves | all boxes in order, robot waving
glowing lock on a dark door | open lock | lock closing | lock closed, green ring around it | door covered by a glass shield
empty glass server cupboard | empty | one glowing tray inside | half full | full, all lights green
chain of five glowing steps on a wall | first step lit | three lit | all lit | all lit with a light ball running back to the start
old computer on a dusty shelf | dusty and dark | being cleaned by two hands | open with a new glowing part | running as a small server with green lights
chat bubbles without words above a shop counter | one grey bubble | grey and green bubble | four bubbles | bubbles melting into one glowing tick
blank glowing screen in the air and a pair of hands | empty frame | three boxes placed | boxes joined by lines | finished app screen without words, buttons glowing
cloud of light above a small town at night | cloud alone | threads going down to ten houses | small cubes rising on the threads | cloud full of cubes, houses lit
fishing hook before a laptop | hook with a glowing letter | hand reaching for it | shield closing between hand and hook | hook broken, letter fading''',
'wallet':'''kitchen table with a paper shopping bag | bag full, purse thick | bag emptier, purse thinner | bag half, purse thin | both purse and plan notebook in order, small plant beside
woman at a bright window with a coffee cup | closed laptop | laptop open, thinking | writing in a notebook | smiling, notebook closed
white piggy bank on a pale blue table | empty table beside it | hand dropping a coin | coins around it | bigger piggy bank next to it
credit card without print and a pair of scissors | card whole | scissors open at the card | cut half through | two pieces, clean table
house key on a white table and a small model house | key far from the house | key near | key in the door | door open, warm light
row of small blank delivery boxes at a door | one box | four boxes | nine boxes blocking the door | door free again, one box
stairs made of pale blue blocks with a young man | on the first step | on the third | on the sixth | on the top in the sun
shopping trolley in a bright aisle | empty | a few fruits | overfull with boxes | sensible, half full, list in the hand
two glass jars, one for today and one for later | all coins in the left jar | a few in the right | equal | right jar full
small paper boat on a wide pale blue sea with a graph shaped wave | calm | wave rising | boat on the high wave | boat calm again, further ahead''',
}
WARM='|'
M=json.load(open(R+'/plan/pictures-map.json'));O=[];seen=set()
old=[l for f in('200',) for l in open(f'{R}/plan/pictures-{f}.txt')]
need=[f'kalam_space_{i:02d}' for i in range(3,51)]+['nattu_ard_01','nattu_ard_02','gtc_data_24','gtc_data_25']
D={m[1]:m[2].strip() for l in old if (m:=re.match(r'\d+\. (\w+) \| (.*)',l))}
for k in need:O.append((k,D[k]))
for c,t in T.items():
    for i,l in enumerate(t.split('\n'),1):
        p=[x.strip() for x in l.split(' | ')];assert len(p)==5,(c,i,len(p))
        for s,x in zip('abcd',p[1:]):
            k=f'{c}_mv_{i:02d}_{s}';h=scenes.hid(c,f'{p[0]}: {x}');assert h not in seen,k;seen.add(h);M[k]=h
            O.append((k,f'{p[0]}: {x}' if s=='a' else f'SAME picture as {c}_mv_{i:02d}_{chr(ord(s)-1)}, same camera, only now: {x}'))
print(len(O));assert len(O)==500
json.dump(M,open(R+'/plan/pictures-map.json','w'),indent=0)
S={}
for f in('200','400'):
    for l in open(f'{R}/plan/pictures-{f}.txt'):
        if l.startswith('STYLE '):S[l.split(':')[0]]=l.strip()
order=['STYLE ZERO','STYLE NATTU','STYLE VAZHI','STYLE MONEY','STYLE GALAXY','STYLE WALLET'];nm=dict(zip(order,['kalam','nattu','vazhi','fintech','gtc','wallet']))
H='''500 PICTURES (JPG, 16:9 landscape, 1280x720 or larger). File name = the name after the number + .jpg, for example kalam_mv_01_a.jpg

RULES FOR ALL
- NO text, letters, numbers, logos or watermarks anywhere, also not on papers, screens, coins, notes, clocks or boards. No maps, flags or state emblems. No real or famous persons, no real company or space agency marks. The whole picture is filled, no frame. One picture per file: never a collage or a split picture.
- Lines 1-52 are single pictures.
- Lines 53-500 are MOVING SCENES, four pictures each: a, b, c, d. They will be joined into one short moving clip. So make a first. Then make b by EDITING picture a, c by editing b, d by editing c. Camera, angle, size, background, colours, light, people and clothes stay exactly the same (unless the line itself changes the light). Only the action goes one step further.
- Every scene looks different from the other scenes: some very near, some far, some from above, some from below.

STYLES (first word of the file name)
'''
open(R+'/plan/pictures-500.txt','w').write(H+'\n'.join(nm[s]+' = '+S[s] for s in order)+'\n\nLIST\n'+'\n'.join(f'{i}. {k} | {p}' for i,(k,p) in enumerate(O,1))+'\n')
