"""Mission texts of gen_missions.py: the larger areas, the peoples, the economies, the
politics, and the nations with a column of their own. Same form as mission_lands.py.

more goals: zN hold N cities   kN N cities of the ruling culture   capN capital with N development   BTYPE.N buildings
  anywhere   free   cmd a commander in chief   union a constitution of its own   mon rep monarchy, republic
  legit.N legitimacy or tradition   faith.N religious unity in %   old.N opinion of us in the old country (or it is gone)
  ideas.N idea groups complete   noloan   power   heavy.N   sub.N subjects   gen.N generals
  here.N N provinces of the area (larger areas only)
"""
GROUPS = {
"american_territory": """
From the Ocean to the Mountains|A strip of towns between the surf and the blue ridges: that's all we are so far, however large we talk.|here.12|pr.10 col
One Post Road|A letter from the north to the south goes by sea, or not at all. One road, one post and one price would do more than ten speeches.|here.25 Btrade.4|gold.200 D.50
Over the Ridge|A king once drew a line along the mountains and forbade us to cross it. We've lost the map.|here.40 xohio.5|cohio clouisiana
A Capital Nobody Likes|Every state wants the capital, and none wants its neighbour to have it. A swamp in the middle will offend everyone equally.|cap25 stab.2|A.100 cap
From Sea to Shining Sea|We're too large for one bed, too loud for one table, and still one nation.|here.70 pres.40|KLDM""",
"canadian_territory": """
A Few Acres of Snow|A philosopher once called it that. He'd never seen it in October.|here.12|pr.10 col
By Paddle to the Interior|Thirty-six feet long, birch bark, eight men and four tons of cargo: that's what our roads are made of.|here.25 gfur.6|gold.200 cruperts_land
The Border along the Lakes|South of the lakes live people who think we're waiting for them. We aren't.|Bfort.4 army.25|at.15 cohio
Two Shores|Atlantic fogs and Pacific rains should learn to share one government. A road would help, and it'll be a long one.|here.45 xoregon.2|coregon A.50
Peace, Order, and Firewood|It isn't a stirring motto, but nobody has yet frozen under it.|here.70 stab.2|KUMF""",
"gran_colombian_territory": """
Three Capitals|One city has the poets, one the soldiers and one the gold altars. Each has written to the other two that it's ready to lead them.|here.12|pr.10 D.50
The Post over the Páramo|The post rider crosses three ranges and four climates, and is out of date when he arrives.|here.25 Btrade.4|gold.200 A.50
Ports of the Two Oceans|Coffee and cocoa go out by one ocean, and hats and quinine by the other. The customs houses should at least know of each other.|Bdock.3 navy.15|nt.15 cguyana
A Congress at the Isthmus|All the nations of the new continent are invited to meet halfway. Bring your own mosquito net.|ally.2 dip.16|D.150 pr.10
Not Ploughing the Sea|Whoever serves a revolution, a great man said when he was tired, ploughs the sea. We shall see what comes up.|here.55 stab.2|KLRA""",
"peruvian_territory": """
The Road of the Four Quarters|Stone roads run along the spine of the mountains, with a rest house at each day's walk. We need only sweep them.|here.10|pr.10 gold.100
Terraces|Whoever built these fields fed ten million people from a cliff. We should ask their grandchildren how.|here.20 stab.1|col A.50
Silver to the Sea|Llamas to the pass, mules to the port, and ships to everywhere.|ggold.2 Bdock.2|gold.300 nt.10
High and Low|The mountains and the coast have never agreed on anything, starting with breakfast.|here.34 legit.60|cchile cquito
The Union of the Andes|Two countries that look alike from below, and one name that both can live with.|here.44 stab.2|KXPF""",
"venezuelan_guyana": """
West of the River|The border was drawn by a man who never came here, and will be argued over by men who never came here either.|here.2|pr.10 col
Rapids and Portages|Every river falls over the edge of the highlands. Boats go up by rope, bad language and luck.|here.3 Btrade.1|gold.100 cguyana
The Lost World|Flat-topped mountains stand above the clouds, with water falling off them for half a mile.|here.3 adm.12|A.100 pr.10
The Mouths of the Great River|At high water a brown stain reaches a hundred miles out into the ocean. Whoever rules here rules the stain.|here.4 navy.8|cvenezuela nt.10
A Nation of Rivers|We have six peoples, twelve languages, and a single road, which goes to the airless side of the forest and stops.|xguyana.8 stab.2|KCUT""",
"brazilian_guyana": """
The Unloved Coast|Everybody has owned it, and everybody has traded it away for an island.|here.1|pr.10 col
Behind the Sea Wall|The sea is higher than the fields. This gives the people here a certain discipline.|here.2 Bprod.1|gold.125 cguyana
Fever and Pepper|The pepper is excellent. About the fever we've written to the ministry.|here.2 stab.1|gold.100 D.50
Peace with the Forest Towns|The free people of the upper rivers have beaten each of our columns. An oath, drunk from one cup, has worked better.|stab.2 dip.12|D.100 cgraopara
A Country between Giants|Between two great rivers and two great neighbours lies a country that everybody forgets, and which likes it that way.|xguyana.7 legit.60|KVTC""",
"brazilian_territory": """
A Land without End|The coast alone takes a ship a month. The rest has been measured by nobody, though several people have said they did.|here.12|pr.10 col
Sugar, Gold, and What Comes Next|First there was a wood that gave the country its name, then sugar, then gold. Each time everyone moved.|here.25 Bprod.4|gold.250 A.50
The Banner Bearers' Borders|A treaty drew a straight line through the land. Our people walked past it without noticing.|here.45|cparaguay cupper_peru
Too Big to Break|Our neighbours fell into twenty pieces. We've looked at how they did it, and shall do something else.|stab.2 legit.70|L A.100
Giant by Nature|Beautiful, strong, and lying down, as the song says, in a splendid cradle. It may be time to get up.|here.70 pres.40|KPXC""",
"central_american_territory": """
Five Volcanoes on a Shield|Five states, five volcanoes and one flag. The volcanoes are the reliable part.|here.6|pr.10 D.50
The Muleteers' Republic|All that moves here moves on a mule, and the mules know no borders.|here.12 Btrade.3|gold.150 cchiapas
Between the Oceans|Everyone who looks at a map of us reaches for a pencil and draws a canal.|Bdock.2 navy.12|nt.15 gold.100
No Filibusters|There is always an adventurer with fifty rifles and a letter from a bank. We'll meet the next one at the beach.|army.20 Bfort.2|at.20 cyucatan
The Great Homeland|Small countries make small history, a general said, before they shot him. We'd like to have both, him and the homeland.|here.26 stab.2|KTDV""",
"australia_territory": """
Upside Down|Christmas is in summer, the swans are black, and the trees keep their leaves and drop their bark.|here.8|pr.10 col
Who Has Been Here|It isn't an empty land. Paths cross it from water to water, and each has its own song.|stab.1 here.14|A.100 L
Five Gauges of Rail|Each colony has laid its rails to its own width. At the border everybody gets out, at midnight, and complains.|here.25 Btrade.3|gold.250 cnorthwest_territory
The Inland Sea|There must be one, the explorers say, and take a boat along. It's a large desert, but they've a very fine boat.|here.34 adm.18|A.100 pr.10
One Continent, One Nation|No other nation has a whole continent to itself. We'll use the edge.|here.42 stab.2|KBCD""",
"caribbean_territory": """
Islands in a Row|From the last island one can see the next. That's how everyone who ever came here arrived.|here.4|pr.10 nt.5
Sugar and Bones|One earns more here in a year than elsewhere in ten, and few live to see the third year. This cannot stay as it is.|here.10 gsugar.4|gold.300 D.50
No Peace beyond the Line|The treaties of Europe end at a certain longitude. So does our patience.|navy.25 Bfort.3|nt.20 ccuba chispaniola
Hurricane|You smell it a day before. Then you nail the shutters down, and find out who your neighbours are.|stab.2 tr.300|A.75 D.75
A Nation Made of Sea|Other countries have rivers between their towns, and ours have weather.|here.20 navy.35|KNTU""",
"mexican_territory": """
From the Desert to the Jungle|In the north it hasn't rained for a year, and in the south it hasn't stopped.|here.15|pr.10 A.50
Two Hundred Fathers, One Table|The bishop, the general, the landlord and the mayor of the smallest village all want to sit nearest to the president.|here.30 stab.1|L gold.150
The Bells of September|A village priest rang his bell one Sunday before dawn, and it wasn't for Mass.|army.25 cmd|at.20 cyucatan
So Far from Heaven|We've got too much of everything, and too near a neighbour.|Bfort.5 here.45|ctexas cnew_mexico
The Eagle and the Cactus|The sign was an eagle on a cactus, eating a snake. We've found the lake, and we're staying.|here.65 pres.40|KXMA""",
"southern": """
Porch and Field|There's a white house on a rise, a long row of cabins behind it, and between the two everything nobody talks about at dinner.|z8|pr.10 gold.100
The Fire-Eaters|Some gentlemen in the assembly want a new nation by Friday. The older gentlemen want to know who'll buy the cotton.|z14 stab.1|D.50 at.10
Generals Enough|Every second son went to the military school. We don't lack anyone to lead, only boots.|army.25 cmd|at.25 M.100
King Cotton's Embassy|Europe's mills can't run without us, says the envoy. Europe's mills have two years of cotton in the shed.|ally.1 inc.12|gold.200 D.100
Whatever Rises Again|A nation built on other people's backs will one day have to look behind it.|z30 stab.2|KMAU""",
"plata": """
The Port and the Provinces|The port lives from the customs, the provinces live from what's left. This will take about sixty years to discuss.|z7|pr.10 gold.100
Red Ribbons, Blue Ribbons|One can tell a man's politics by the ribbon on his hat, and if he has no ribbon, by the state of his windows.|stab.1 army.15|at.10 L
The Conquest of the Horizon|South of the last fort there's grass, then wind, then stories about giants.|z16 army.20|col M.75
Beef for the World|Somebody has found out how to ship meat on ice. The cow, up to now a landscape, is becoming an industry.|Bdock.2 inc.12|gold.300 cchile
The Silver Republic|There's no silver, there never was, and the river's name is a lie. All the rest is true.|z32 stab.2|KTPD""",
}

PEOPLES = {
"en": """
The Rights We Brought Along|They came with a Bible, an axe, and a clear idea of what the king could not do to them.|k5|L A.50
Town Meeting|Everyone may speak, and everyone does. By midnight there's a new bridge and a feud.|k10 stab.1|A.75 pr.5
Taxed without Being Asked|It's only a small stamp, on every newspaper, contract and pack of cards. The price isn't the point.|free gen.1|at.10 M.75
Heirs of the Common Law|We've thrown out their governor and kept their judges.|Bcourt.3 legit.70|D.75 A.75
A More Perfect Union|What our cousins across the ocean grew by accident, we shall write down on purpose.|k25 stab.2|KLRT""",
"sc": """
Cleared Off the Land|The landlord wanted sheep. So the glen came here, with the piper, the minister, and the names of all its fields.|k5|col M.50
Ledger and Claymore|The Lowlander keeps the accounts, and the Highlander guards them. Each thinks he has the other working for him.|Btrade.2 army.8|gold.150 at.5
Make Good the Darien Debt|Once a whole kingdom put its savings into one colony, and lost them in two summers. Never again on credit.|tr.300 noloan|gold.150 D.75
Schools, Whisky, Engines|Give a cold country porridge and a library, and in a hundred years it'll have invented everything.|Btax.3 adm.14|A.150 I
Nobody Provokes Us Unpunished|That's what the thistle says, in Latin, to be polite.|k20 army.20|KAMT""",
"ie": """
Wild Geese|They've served in every army of Europe but their own. Now there's one of their own.|k4 army.6|at.15 M.50
No Rent, No Landlord|It's the first harvest within living memory that nobody else will come to collect.|k8 stab.1|col pr.10
The Hedge School|The master teaches Latin, sums and the kings of Ulster, and somebody watches the road, out of habit.|Btax.2|A.100 I
The Harp without the Crown|They kept our harp on their coins and put a crown above it. We'll strike it again, without.|free legit.70|L pr.10
An Island in Every Harbour|There's one of us in each port of the world, homesick, generous, and with news.|k18 Bdock.2|KVMC""",
"wl": """
Prince Madog's Children|Three centuries before the others, a prince sailed west with ten ships. There are light-haired Indians who say their prayers in Welsh, someone's cousin has heard.|k3|pr.15 col
A Chapel by the Stream|Four walls, no steeple, and singing that takes the roof off.|k6 faith.80|L A.50
Slate and Coal|Our people know what's under a mountain, and how to come up again.|Bprod.2|gold.150 A.50
A Language to Quarrel In|Here nobody hangs a board round a child's neck for speaking as its mother does.|k12 stab.1|D.75 L
New Land of My Fathers|The song makes grown miners cry. We have given it a second verse.|k18 legit.75|KULP""",
"fr": """
Runners of the Woods|Without a licence, without a map, and usually with a wife in the next village who has both.|k5 dip.8|D.75 gold.75
The Seigneur's Mill|All must grind their corn at the lord's mill, and all agree that he grinds it badly.|k10 Btax.2|gold.125 L
A Fort at Every Bend|Our engineers can't see a river bend without imagining a bastion on it.|Bfort.3 mil.12|M.100 at.10
Salon in the Wilderness|The nearest theatre is an ocean away. So we've built one, and quarrel over the seats as at home.|cap20 adm.14|pr.15 A.100
Greatness|One can't explain it to foreigners. One can only build it, and ask them to come and look.|k25 power|KVAR""",
"es": """
Cross, Sword, and Notary|With every banner went a clerk, to read the natives a summons in Latin and take down that they hadn't replied.|k5|A.75 pr.5
The Town Council|The governor comes and goes. The council stays, and has a drawer for his orders: obeyed, it's written on it, but not carried out.|k10 stab.1|L D.50
Born on the Wrong Side of the Ocean|Of a hundred and seventy viceroys, four were born here. We've counted, and we've gone on counting.|free legit.60|at.10 M.75
One Table for All Castes|There are sixteen paintings in the palace to show what children come from which parents. The painter's own family isn't in them.|stab.2 k18|D.100 A.75
The House of the Cousins|We share a tongue, a faith and a temper with all our neighbours. Only the borders are a misunderstanding.|k25 ally.2|KXVM""",
"ct": """
The Oath of the Consuls|We, who are worth as much as you, swear to you, who are no better than us. It's still the best oath ever written.|k3 free|L pr.10
Counting House by the Sea|A sack of almonds, a bolt of cloth, three languages and no wasted words.|Btrade.2|gold.150 D.50
Mountain Riflemen|They wear rope sandals and carry short muskets, and they knew about each path before the path did.|army.10 mil.12|at.15 M.50
The Mills on the River|One brother holds the land, and the others are sent to get rich.|Bprod.3 inc.8|gold.200 A.75
Sense and Madness|One needs a good deal of the first to pay for the second.|k15 stab.2|KPTL""",
"bq": """
Whalers' Secret|They were on these shores before the famous ones, and told nobody, since they'd found the whales.|k3 Bdock.1|nt.10 gold.75
Under the Oak|Every lord must come beneath the tree and swear to keep our laws, or he isn't our lord.|k5 stab.1|L A.50
Second Sons|The eldest gets the farm, the second a ship, the third a parish in the mountains of Peru.|k9|col M.50
Iron and Wool|The anvil at home was the loudest thing in the valley. Here the valley is larger.|Bprod.2 inc.6|gold.175 p
Older than Anybody|Nobody knows where we came from, and we've stopped asking. We're here.|k15 legit.75|KNUF""",
"pt": """
To Sail Is Needful|To live is not, runs the old saying, and it was meant for sailors who had looked at the ship.|navy.6 k4|nt.10 pr.5
Settling Where One Lands|They arrive with nothing, marry on the spot, and by Sunday they are arguing with the priest in two languages.|k10|col D.50
Longing|There's a word for it that no one else has. It's sung, badly lit, after midnight.|stab.1 old.0|pr.15 L
Azulejos and Gold Leaf|Outside, a plain wall. Inside there's so much gold that the saints look embarrassed.|Btax.3 cap18|A.100 D.50
The Hidden King|He rode into a battle in the desert and will come back one foggy morning. In the meantime we'll manage.|k22 legit.80|KTCN""",
"nl": """
Drain First, Pray After|Where others see a swamp, they see land that's merely wet.|k4|A.75 col
Shares in Everything|One man buys the bow, one the stern, and a widow in the next street has a sixteenth of the profit.|Btrade.2 inc.6|gold.200 D.50
The Tolerant Till|Nobody here's asked what he believes, provided he pays in coin.|k8 stab.1|D.75 L
Pillars of the Community|Every church has its own school, its own bakery, and its own opinion of the other bakeries.|Btax.2 k13|A.100 gold.100
Small Country, Large Purse|We've always been smaller than our enemies and richer than our friends.|noloan tr.500|KTPE""",
"de": """
Sauerkraut and Hymnals|They fled a prince, a war, or a second son's share, and brought their own seeds.|k4|col A.50
The Club for Everything|Wherever three of them meet there are a chairman, a treasurer, and a rule about the third.|k8 stab.1|A.100 L
Barns before Houses|First comes a barn for the cattle, then a barn for the hay, and in the tenth year, if it's dry, a house.|Bprod.2|gold.150 t
Officers without a War|Half the captains of the old country are looking for work, and all of them know how to drill.|army.12 mil.14|at.20 M.75
The Last Homeland|At home it takes a passport to get to the next village. Here we can finally be one people, since nobody's watching.|k18 stab.2|KPDA""",
"se": """
New Sweden Once More|The first colony had six hundred people and one axe too few. It was handed over for the price of a cannonade.|k3|pr.10 col
Forest Finns and Fence Poles|Burn the forest, sow rye in the ash, move on. It's hard on the forest, but it's quick.|k6|t A.50
Boys in Blue|They march in step, sing psalms, and hold their fire until they can see the buttons.|army.10 mil.12|at.20 M.50
Order in the Parish Books|Name, birth, reading, catechism, reason of death: nobody is allowed to be lost.|Btax.2 stab.1|A.150 L
A Small Empire|Grandfather's generation ruled a sea. We'd rather have good roads.|k16 stab.2|KDBL""",
"dk": """
The Flag That Fell from Heaven|Small harbours in warm places: it was a modest empire, and it paid.|k3 Bdock.1|gold.100 nt.10
Neutral Bottoms|When everyone else is at war, somebody still has to carry the coffee.|Btrade.2 dip.12|gold.200 D.50
The Peasants' Pew|The farmer is no longer tied to the farm. He's stayed anyway, but now he hums.|k7 stab.1|L t
First to Forbid It|A king of ours was the first in Europe to forbid the trade in slaves, with ten years' notice, so as not to be hasty.|stab.1 k10|pr.20 D.50
What Outwardly Was Lost|What's lost abroad, a poet says, must be won at home. This is our home now.|k16 legit.75|KTUV""",
"no": """
Farms on the Edge of the Fjord|The old farm was so steep that they tied the children to a post. They find it flat here, and a little dull.|k3|col pr.5
Stockfish|Split, dried in the wind, hard as a plank, and good for ten years. It has paid for cathedrals.|Bdock.1 navy.5|gold.125 nt.10
Leif's Houses|There are turf walls on a headland and an iron nail among the ashes. They really were here.|k6 adm.10|pr.20 A.50
Free Farmers|We've never had serfs, and hardly any nobles. The few we had were eaten by the plague.|k10 stab.1|L M.50
All for the Homeland|Seventeen of us sat on a hill in May, and wrote a constitution in five weeks, before anybody could stop us.|k16 legit.75|KNLC""",
"fi": """
Axe, Fire, Rye|A Finn with an axe needs no landlord, no plan, and no conversation.|k3|col p
A Sauna before a Church|First the sauna is built, then one lives in it, then one's born and dies in it, and then the rest of the village comes.|k5 stab.1|D.50 L
Riders Who Hack|Hack them down, they shout, and lie flat on the horse's neck.|army.8 mil.10|at.20 M.50
Songs of the Lake|An old woman knows eleven thousand lines by heart, about a mill that ground out gold. Somebody should write them down.|Btax.1 adm.12|A.100 pr.10
Grit|There's a word for going on after it's become impossible.|k12 stab.2|KFAU""",
"it": """
Not a Nation, a Kitchen|A Genoese, a Venetian and a Tuscan have agreed on a menu. It is a start.|k3|D.75 pr.5
The Name on the Map|The continent bears one of our names. It's only fair to have somewhere on it to sit down.|k6 dip.12|pr.15 D.50
Bankers to the Wilderness|We lent money to emperors. We can lend it to beaver trappers too, who at least pay it back.|Btrade.2 inc.8|gold.200 A.50
Marble and Opera|First there was a town square, then a loggia to look at it from, and then a scandal in the second act.|cap18 Btax.2|pr.20 A.75
We Have Made the Country|Now, as somebody said, one must make the people.|k16 stab.2|KRTB""",
"cu": """
The Duke's Fleet|A duke with a duchy the size of a county had forty-four warships and an island in the sun. Everyone laughed, except his shipwrights.|k2 navy.4|nt.15 pr.10
Seven Bastions|The old fort on the island had seven bastions, one for every hill at home.|Bfort.1 k4|at.10 M.50
Amber for Sugar|What the sea throws up at home buys what the sun grows here.|Btrade.1 inc.4|gold.125 D.50
Songs of the Serfs|There are four lines to a song, and a million songs, and never a lord in any of them.|k7 stab.1|L A.75
A Large Idea|It turns out that one can lose a duchy and keep an empire.|k12 Bdock.1|KNTV""",
"lt": """
From Sea to Sea, Again|The old grand duchy once reached from one sea to the other. We're acquainted with the idea.|k3|pr.10 M.50
Oaks and Thunder|Ours were the last in Europe to be baptised, and the oaks haven't been told.|k5 stab.1|L D.50
The Knight on the White Horse|He's been chasing somebody across our shield for four hundred years.|army.9 mil.10|at.15 M.50
The Statute|All the laws are in one book, in a language people could read. The neighbours were shocked.|Bcourt.2 adm.12|A.150
In Our Own Name|We had a long marriage with a louder partner. This house is in our name alone.|k13 stab.2|KLAM""",
"pl": """
For Your Freedom and Ours|They've fought for everyone's freedom so often that it was high time to have some.|k3 army.6|at.15 pr.5
Golden Liberty|Any gentleman may stop the whole parliament with two words. We've brought the liberty, and left the two words at home.|k6 stab.1|L A.75
Winged Horsemen|Wings of eagle feathers on the saddle: nobody knows what for, but nobody who's heard them coming has asked.|army.12 mil.12|at.20 M.75
Learned Priests and Mad Astronomers|One of ours stopped the sun and set the earth going. We've every confidence in our surveyors.|Btax.2 adm.14|A.150 I
Not Yet Lost|So long as we live, goes the song. We are living, and further off than anyone would've thought.|k16 stab.2|KAVC""",
"cz": """
The Hidden Seed|They hid their books in barn walls, crossed the border by night, and came here to read them aloud.|k2 stab.1|L pr.10
Brethren's Houses|One house is for the single men and one for the widows, and there's a trombone choir on the roof for funerals.|k4 faith.80|A.75 D.50
The Teacher of Nations|Children should learn with pictures, the bishop wrote, and girls as well. People thought it was the exile speaking.|Btax.2|A.150 I
Glass and Fiddles|Every Czech is a musician, and those who are not can blow glass.|Bprod.2 inc.5|gold.175 p
Truth Prevails|It does take its time, and it helps to have a wagon fort.|k12 stab.2|KULF""",
"hu": """
Horse, Plain, Sky|The great plain here's bigger than ours, and nobody has sung about it yet.|k3|col at.5
Hussars|We gave the world the hussar, and the world has been trying to grow the moustache ever since.|army.8 mil.12|at.20 M.75
The Golden Bull|A lord may resist a king who breaks his word. It's written down, and has a seal on it like a soup plate.|Bcourt.2 k6|L A.75
Paprika|A gift of the Turks, by way of these very shores. It's come home, and doesn't recognise anything.|Btrade.1 inc.5|gold.150 D.50
The Word of the Motherland|Our language is related to nobody within a thousand miles, and here it's related to nobody within five.|k13 stab.2|KAFL""",
"ro": """
Rome's Grandchildren|Some legions were left behind on the wrong side of a river. They have since got used to that.|k2|pr.10 A.50
Transhumance|Down in autumn, up in spring, and the dogs know the way.|k4|gold.100 col
Painted Churches|The Last Judgement is on the outside wall, so that those who come late can see where it leads.|Btax.2 stab.1|pr.15 L
Outlaws of the Forest|He takes from the boyar and gives to the poor, or anyway he takes from the boyar.|army.8 mil.10|at.15 M.50
An Island of Latins|Surrounded by others we stayed what we were. The sea around us is a different one now.|k12 stab.2|KUXF""",
"ru": """
Soft Gold|From the Urals to the ocean in sixty years, and all of it for a small animal with a good coat.|k3 dip.6|gold.125 col
Beyond the Last Ocean|When the land ended, they built boats, poorly, and went on.|k6 navy.5|nt.10 pr.10
Hermits and Hunters|A monk lives alone on an island and takes the hunters' side less often than they would like.|faith.75 stab.1|D.75 L
The Wheat Fort|Everything freezes in the north, so we'll grow bread in the south, by a warm sea, and teach the garrison to like figs.|k12 Bfort.2|gold.150 ccalifornia
God Is High and the Tsar Is Far|He used to be far away. Now he's on another planet.|k18 stab.2|KCMF""",
"ua": """
Beyond the Rapids|Below the rapids no lord's writ was good. This time we've gone below the ocean.|k3 army.6|at.15 M.50
Black Earth|Take a handful, press it, and see whether it remembers your fingers.|k5|t col
The Host Elects|Hats fly into the air, somebody's covered with mud as a warning against pride, and there's a new hetman.|k8 stab.1|L at.5
Letters to a Sultan|The clerk's crying with laughter, and the whole camp is helping him with the adjectives.|dip.12 army.12|pr.20 D.50
Glory and Freedom|Neither has died yet, says the song. They've been very ill.|k13 stab.2|KMAX""",
"yu": """
Free Men of the Frontier|The empire gave them land and a musket and told them to stand between it and the other empire.|k3 army.6|at.15 M.50
Sailors of the Small Republic|A city no bigger than its own walls had two hundred ships and an envoy at each court.|Bdock.1 navy.6|nt.10 gold.100
Songs to One String|A blind man with a one-stringed fiddle keeps the archive. It rhymes, and it isn't objective.|k6 stab.1|pr.15 L
The Household|Forty people live under one roof with one purse and one grandmother. It's a stronger state than most.|k9|gold.125 col
Brothers, More or Less|It's the same language, with three names for bread. Here at least there are no old graves to argue over.|k13 stab.2|KMUN""",
"gr": """
A Colony, As Our Fathers Knew It|They took fire from the hearth of the mother city, and carried it across the sea. We know how this is done.|k2|pr.15 A.50
Captains of the Archipelago|Give them an island, a wind and somebody else's blockade.|navy.6 Bdock.1|nt.15 gold.100
The Secret School|My bright little moon, light my way to go to school. No one is sure it ever existed. We'll build it now.|Btax.2|A.150 I
Freedom or Death|There were two stripes for each syllable, someone counted later, and it came out right.|army.10 free|at.20 M.75
The Great Idea|It began with a city we don't mention without sighing. It can be founded twice.|k12 cap18|KVNR""",
"zh": """
The Treasure Fleet Didn't Turn Back|At home they burned the logbooks. We had already unpacked.|k3|col pr.5
A Hall for the Ancestors|The dead have come along in small wooden tablets, and have been given the best room.|k6 stab.1|L D.50
Mutual Aid Society|Everyone from the same village pays in, and nobody drowns alone. The accounts are better kept than the treasury's.|Btrade.2 inc.5|gold.150 A.50
The Examination|Any farmer's son may sit it. The question this year was how to govern a country without an emperor nearby.|Bcourt.2 adm.12|A.150
Heaven Is High|And the emperor is far away. It used to be a complaint.|k15 stab.2|KTPX""",
"ja": """
Red Seal Ships|The shogun's licence was good for one voyage. Nobody wrote down that it had to be a return.|k3|nt.10 D.50
Masterless Men|Ten thousand swords without a lord, and a continent without a road. It was somebody's best idea in years.|army.6 mil.8|at.15 M.50
Rice Will Grow Here|So said the old man in the first year, and in the second, and in the third. In the fourth it did.|Btax.2 k7|D.75 p
The Closed Country Is Behind Us|Whoever left could not come home, on pain of death. That settled where home was.|Bdock.2 dip.12|nt.15 pr.10
A Sun That Rises in the West|From this shore one sees it set over the old country. The poets are still working on it.|k15 stab.2|KNMB""",
"ko": """
White Clothes|They wear white to the fields, and it comes home white. The neighbours have given up explaining it.|k3|col D.50
Letters for Everyone|A wise man learns them in a morning, said the king who made them, and a fool in ten days. We've brought the ten-day primer.|Btax.2 adm.10|A.125
Turtle Ships|A roof with spikes on it, and a dragon's head that smokes. The pirates of this ocean had not been warned.|navy.6 mil.10|nt.20 M.50
Jars in the Ground|They bury their cabbage in autumn and dig it up in spring. It has kept more colonies alive than gunpowder.|k7 stab.1|L gold.125
Even If the Sky Falls|There's a hole to climb out of, says the proverb. This is the hole, and we've furnished it.|k13 stab.2|KFNU""",
}

ECONOMIES = {   # goods that make it, and five missions
"mines": ("gold silver copper iron gems salt", """
Pick and Pan|One man finds something shiny in a stream, and by the end of the month there's a street with eleven bars on it.|tr.100|gold.75
Timber for the Shafts|The mountain gives nothing for nothing. It wants props, pumps and people.|Bprod.1|gold.100 A.50
A Mint of Our Own|Why send it over the ocean, to have it come back with somebody else's face on it?|Bprod.3 adm.12|gold.200 pr.5
The Miners' Guild|They work in the dark for the comfort of others, and they'd like to say something about the ventilation.|stab.1 inc.8|A.75 L
Deeper|The easy ore has gone. What's left needs steam, mathematics, and nerve.|Bprod.5 adm.18|KPXI"""),
"plantations": ("sugar cotton tobacco coffee cocoa dyes tea", """
The First Cash Crop|Food one can always buy, the planters say, and plant right up to the doorstep.|inc.3|gold.75
Wharves and Warehouses|The harvest can't wait for the ship, nor the ship for the harvest. There has to be a roof between them.|Btrade.1 Bdock.1|gold.100 D.50
Debts to Distant Merchants|The house has a portico, and the portico has a mortgage.|noloan tr.200|gold.150 D.50
The People Who Do the Work|All of this wealth passes through hands that own none of it. Nobody sleeps well in a house like that.|stab.2|L A.75
The World's Breakfast Table|Something to sweeten it, something to stir, and something to smoke afterwards.|Bprod.4 inc.15|KPTX"""),
"furs": ("fur", """
A Winter Partner|The traders who last are those who marry into the country and shut up at the council fire.|dip.6|D.50 pr.5
Posts on the Rivers|One log house, one flag, and a counter: a post at each fork holds more land than a regiment.|Btrade.1|gold.100
The Fashion in Hats|Our whole trade hangs on what gentlemen in distant cities put on their heads.|gfur.3 inc.5|gold.150 D.50
After the Beaver|There are fewer every spring. Those who can also farm, fish or saw won't have to notice.|Bprod.2 adm.12|A.100 col
From Forest to Province|Where a trapper's path was there's a road now, with a toll on it.|z14 Btrade.3|KTCD"""),
"farms": ("grain livestock wine", """
The First Good Harvest|Nobody starved this winter. It's been entered in the church book as a miracle, and in the account book as wheat.|tr.75|col
Mills|The wheel turns, the miller takes his tenth, and the whole district knows the news.|Bprod.1|gold.75 A.50
Too Many Sons|A good farm feeds six children, and there are nine. Behind the last field there's another valley.|z8|col M.50
A Yeoman in Every House|He owns his land, votes as he likes, and keeps a musket over the door. Governments should be careful with him.|stab.1 army.10|at.10 L
Bread for Two Continents|When they've a war over there, they eat from our fields.|Bprod.4 inc.14|KDMX"""),
"herds": ("wool leather cloth", """
Grass|It's too dry to plough, too wide to fence, and exactly right for something that walks.|z4|col
The Round-Up|Once a year all herds are driven together, and the brands are read. There's always a surprise.|stab.1|gold.100 L
Wool to the Looms|It leaves by the bale and comes back as a coat, at eight times the price. There's a thought in that.|Bprod.2 inc.5|gold.125 D.50
Men in the Saddle|Whoever can turn a stampede will hardly be frightened by a regiment.|army.14 mil.12|at.15 M.75
The Weaving Towns|Now we'll keep the coat as well.|Bprod.4 adm.16|KPAM"""),
"harbours": ("fish naval_supplies tropical_wood ivory slaves", """
A Beach and Four Boats|All great ports have begun with nets drying on stones.|navy.3|nt.5 gold.50
The Mole|A few thousand baskets of rock dropped into the sea, and one can sleep at anchor.|Bdock.1|nt.10 gold.75
Rope, Tar, and Sailcloth|Behind each ship stand forty trades that have never been wet.|Bship.1 navy.10|gold.125 nt.5
Lights along the Coast|A lamp on every headland: some of our people used to make a living from there being none.|Btrade.2 Bdock.2|D.75 pr.10
The Sea Is a Road|Those inland think that the world ends at the shore. That's where it begins.|navy.25 dip.16|KNTB"""),
}

POLITICS = {
"british": """
No Longer Anyone's Colony|The governor has packed his plate and left. In his office lies the seal, and nobody quite dares to touch it.|free|pr.10 L
A Commander in Chief|Farmers with muskets are a crowd. With one man at the head of them, they might become an army.|cmd|at.10 M.75
Articles or Constitution|Do we want a league of friends or a government? The friends would like to go on thinking about it.|union|A.150 L
Friends in the New World|The old world has its family quarrels. We'd like to have none, or our own.|ally.2 union|D.100 pr.10
Checks and Balances|Three powers of state watch each other so closely that something occasionally gets done.|legit.80 noloan stab.2|KLRT""",
"iberian": """
The Junta|The king's a prisoner, or a fool, or far away. In his name, for now, seven gentlemen have taken over his palace.|free|pr.10 L
The Liberator's Horse|They'll put him on a pedestal in every town. First he has to win.|cmd|at.15 M.75
A Constitution for the Desk Drawer|This is the best one yet. We've had it bound in leather, like the last five.|union|A.150 L
Generals and Barracks|If the garrison is paid, it's a parade. If not, it's a proclamation.|army.20 tr.300 stab.1|M.100 at.10
Order and Progress|One of them comes on horseback, and the other on schedule. We'd like to see them both on one day.|legit.80 stab.3|KXMU""",
"autocratic": """
The Governor Stays On|The company's bankrupt, and the crown busy. The governor has called the notables and told them that he is the state now.|free|A.100 pr.5
Drill|There's a right way to hold a musket, and everyone will learn it, including the innkeeper.|army.12 mil.10|at.15 M.50
A Diet of the Settlements|He has let them sit down in one room. They have begun to talk.|union|L A.100
Files, Stamps, and Straight Roads|Nobody loves the administration, but everyone's letters arrive.|Btax.3 Bcourt.2|A.150 gold.100
A Strong State That Asks First|Authority's easier to bear when it's been voted for, even afterwards.|legit.80 stab.2|KBDR""",
"french": """
Liberty Arrives by Ship|The news from the old country is three months old, and there's been another revolution since.|free|pr.10 L
The Nation in Arms|Every citizen's a soldier. The bakers have asked for an exception.|cmd army.12|at.15 M.75
Declaration of the Rights|There are seventeen articles, on good paper. They say all men, and people have started to ask which.|union|A.150 L
A Law Code in Five Volumes|One law for all, so clear that a peasant can read it in the evening and sue in the morning.|Bcourt.3 adm.16|A.150 D.50
One and Indivisible|Or the kingdom, or the empire. The adjectives stay.|legit.80 stab.2|KRAL""",
"other": """
On Our Own|There were never enough of us to be a proper colony. There are just enough to be a country.|free|pr.15 col
A Man to Lead Us|He was a corporal in some war or other. Here that makes him a marshal.|cmd|at.15 M.75
Our Own Law|We've lived under so many people's laws that we know exactly which parts to leave out.|union|A.150 L
Known at Every Court|Nobody could find us on a map. Now they have to, since we owe them a reply.|ally.2 dip.14|D.150 pr.10
The Small Nation's Turn|The great ones had the continent for three hundred years. Now it's somebody else's turn.|legit.75 stab.2|KVFC""",
}

# nations with a column of their own in place of the politics: key of formable_tags.txt or tag
SPECIALS = {
"region:colonial_texas:pt": """
Where the Sun Goes into the Sea|Lusitania was the farthest province of the old empire. This is as far again, and twice as empty.|free k4|pr.15 cnew_mexico
Riders of the Assembly|The assembly has voted for an army. It consists, for the present, of the assembly.|army.10 cmd|at.15 M.50
Not Another Mexico|They have the silver, the cathedrals, and ten times our number. We've got the river crossings.|xtexas.12 bfort.2|at.10 cnuevo_santander cnueva_extremadura
An Ally across the Swamp|North and east of us live people who also dislike our neighbours. It is the beginning of every friendship.|ally.1 dip.12|D.100 clouisiana
Lusitania Bows to No Master|Three empires have tried to buy it, and one to erase it. The cattle are still branded with an L.|n* stab.2|KAFX""",
"special:lusitania:pt": """
Beyond Texas|The grass doesn't end at the river, so why should we?|z20|cnew_mexico clouisiana col
Lisbon in the West|We need a square by the water with arcades on three sides, and on the fourth, for once, a view of the future.|cap25|cap pr.10
The Two Oceans of the Lusiads|The poet had one ocean to fill ten cantos. We've got two.|navy.20 Bdock.4|nt.20 ccalifornia
A Tongue among Giants|English to one side of us, Spanish to the other. Our schoolbooks will be the third side.|k25 Btax.4|A.150 D.75
Greater Lusitania|Though we came late and poor, and from the smallest house on the street, we've got the largest garden.|z60 power|KTAC""",
"special:plantagenia:fr": """
The Broom Flower|A count once wore a sprig of broom in his hat. It has been planted here, and it's spreading.|free k8|pr.15 L
Three Leopards in the New World|The leopards are English, say the French, and French, say the English. Let them come here and ask.|army.15|at.15 M.75
The Great Houses of Cadie|A dozen families, a thousand columns, and ten thousand people who polish them.|Bprod.4 inc.12|gold.250 L
The Angevin Dream|It once stretched from the Pyrenees to the Scottish border. We've got rather more room here.|z40|clouisiana cohio
Emperor of the New World|The parchment has been in the family for three hundred years. It's time to read it aloud.|z60 power|KVLA""",
"group:canadian_territory:fr": """
Je Me Souviens|I remember, says the shield above the door, and leaves open what. Everybody here knows.|free k10|pr.15 L
The King's Daughters|Eight hundred girls came with a dowry of a cow and a kettle. Half the country descends from them.|k18|col D.50
From the Gulf to the Gulf|One can go by canoe from the ice to the palms, and carry it only a day. That's a kingdom, not a map.|xohio.4 z28|clouisiana cohio
The Great Peace|Forty nations came to the island and planted a tree, with their hatchets under it.|stab.2 dip.14|D.150 pr.15
A France without Paris|Many have dreamt of that, and most of them were French.|z50 cap25|KVCU""",
"group:american_territory:nl": """
Back under the Orange Flag|They sold it for an island of nutmeg. Even the bookkeepers now admit it was a mistake.|free k8|pr.15 gold.150
Lords of the Manor|Fifty settlers in four years, and the river bank's yours to the horizon. The settlers have read the small print.|k15|col gold.100
The Wall and the Broad Way|There's a street along the wall for the brokers, and a wide one for everybody else.|Btrade.4 inc.15|gold.300 D.75
A Union of Provinces|Seven at home, or was it eight? They voted on that too.|z30 stab.2|A.150 L
New Holland Has Its Own Bank|The old one lends to kings. We've stopped that, since they don't pay.|tr.1000 noloan|KTPE""",
"group:american_territory:no": """
Vinland the Good|A thousand years late, and there are still grapes.|free k8|pr.20 col
The Word Skræling|We gave the people here a rude name, once, and lost the first fight. Let's do both things better.|stab.2 dip.12|D.150 L
Ships in the Barrow|At home they buried them with their kings. We'd rather let ours sail.|navy.18 Bship.2|nt.20 cnewfoundland
Sagas of the West|The first poem about this place has been written by someone who was born here.|cap18 k18|pr.15 A.100
Greater Vinland|The sagas mention stone slabs, forests, and a beach without end. We've got to the end of it.|z45 stab.2|KNCV""",
"region:colonial_pennsylvania:se": """
Printz the Tun|The first governor weighed four hundred pounds, and ruled a day's march in every direction. They called him Big Belly, but softly.|free k3|pr.15 L
The Log Cabin|Four walls without a nail, up in three days. The neighbours have begun to copy it.|k6|col t
The Dutch Will Come Again|Last time they came with seven ships and three hundred men, and it was over in ten days, with one dead.|bfort.1 army.12|at.15 cdelaware cjersey
Church Swedish|Three old churches of dark brick stand by the river, where the hymns last longer than the sermon.|faith.80 stab.1|A.100 D.50
The Blue and Yellow River|A river with our farms on both banks is all the empire one needs.|n* stab.2|KDUC""",
"region:colonial_colombia:sc": """
Darien, a Second Time|Two thousand sailed, and three hundred came home. They'd packed wigs, combs and Bibles, and very little to eat.|free|pr.15 col
Door of the Seas, Key of the Universe|That's what the projector called it: trade will beget trade, and money will beget money.|btrade.1 bdock.1|gold.200 D.75
Never Again without Allies|The king himself forbade his colonies to sell them bread. We've drawn our conclusions about kings.|ally.1 bfort.1|at.10 D.75
Friends of the Tule|The people of the coast had asked us to stay. They still remember who kept his word.|stab.2|D.100 L
The Debt Repaid|A quarter of a nation's money went down here. Send them a cheque, with interest, and a drawing of the harbour.|n20 tr.1000|KTVP""",
"region:colonial_alaska:ru": """
The Company Charter|Emperor Paul's seal hangs on it, and the directors sit nine time zones away. In practice it's one man with gout.|free|gold.150 pr.10
Baranov's Castle|He drinks everyone under the table, reads Voltaire's letters, and runs a coast as long as Europe's.|d2613.10|+2613 L
Hunters by Contract|The islanders hunt for us. If we don't soon treat them as people and not as tools, there'll be no one left to hunt.|stab.2 u2|D.100 A.75
A Wheat Field in the South|Bread from the fort in California, tea from Canton, and iron from nowhere.|xcalifornia.1|ccalifornia gold.200
Not for Sale|Two cents an acre, somebody said, was too much for an icebox. Look under the ice.|n* tr.500|KXCN""",
"region:colonial_rio:fr": """
Fort Coligny|On a rock in the bay they built a refuge for both faiths. It took two years until they were fighting over the bread and the wine.|free|pr.15 L
Peace among the Preachers|Is it His body, or does it mean His body? Whoever raises that again at dinner will be put ashore.|stab.2 faith.70|A.100 D.50
The Tupinambá at Court|Fifty of them were shown to the king at Rouen, and asked why grown men obeyed a child.|dip.12|D.150 pr.10
On Cannibals|A philosopher has written that he sees nothing barbarous in that nation, except that they wear no breeches.|cap20|A.100 pr.10
The Antarctic France|It's hardly antarctic, and it's hardly France any more, but the wine list is excellent.|d763.28|KVRT""",
"group:brazilian_territory:nl": """
The Humane Count|He came to make money for the Company, and brought painters, astronomers and an architect.|free|pr.20 A.75
A Palace of Friburgh|It has seven hundred coconut palms, moved there full grown, a zoo, and the first observatory of the continent.|d755.18|+755 I
Sugar for the Company|The directors want dividends. The count's sent them a table made of ivory.|gsugar.4 Bprod.3|gold.300 D.50
Synagogue on the Street of the Jews|It's the first in the New World, and nobody here has thrown a stone at it yet.|stab.2|D.100 L
The Forgotten Holland|They gave it back for eight million guilders and a cargo of salt. It's no longer in the ledger.|z45 noloan|KTPB""",
"region:colonial_venezuela:de": """
The Bankers' Province|An emperor owed a bank more than he could pay. So he gave it a country he had never seen.|free|gold.200 pr.5
In Search of the Golden Man|One governor after another marched inland with armour and horses. The bank would like to see receipts.|n10|pr.15 ccolombia
Miners from Saxony|Fifty miners were sent out, and complained that nobody had asked them. The mines are doing well.|bprod.2|gold.200 A.50
Double Entry|What came in, what went out, and who ate the horse.|noloan inc.10|A.100 D.50
Little Venice on the Lake|Houses on stilts gave the country its name. The rent is due in Augsburg no more.|n* tr.800|KTPX""",
"group:american_territory:se": """
Queen Christina's Gift|She was twelve when she signed the charter, and later gave up a throne to read in peace.|free k8|pr.15 A.50
Copper for Every Roof|The great mine at home has roofed Versailles. There's said to be a mountain of it near the northern lakes.|xuppercanada.2|gold.250 cuppercanada
The Caroleans' Grandsons|Their grandfathers died in the snow without breaking step. They themselves would prefer spring.|army.20 mil.16|at.25 M.100
The Pastor's Book of Plants|A pupil of the great botanist has walked here for three years, and named everything after his friends.|adm.16 k15|A.150 I
The North, Only Larger|Forests, lakes, winters and decent people. We have changed nothing, and lost the war with Russia for good.|z45 stab.2|KDAL""",
"TXS": """
Come and Take It|They lent us one small cannon and asked for it back. The ladies sewed a flag for the answer.|free army.6|at.15 M.50
The Old Mission|Thirteen days, less than two hundred men, and nobody who could be asked afterwards.|d2497.8 bfort.1|at.15 L
The Lone Star|We were a nation once, with an ambassador in Paris, a debt, and a president who dressed like a Cherokee.|union|D.100 pr.15
Everything Is Larger|The counties are larger than kingdoms, and the stories than either.|n*|cnew_mexico cnueva_extremadura
Six Flags|Five others have flown over the capitol. This one we've hung ourselves.|n* inc.15|KAXV""",
"DIX": """
Montgomery in February|A brass band, a borrowed statehouse, and a constitution copied out in five days with a few words changed.|free|pr.10 L
States' Rights, and Which Ones|The governors won't lend the government their muskets. It was what we left for, after all.|z12 stab.1|A.100
The Road to the Capital|Our best general wants to end it in one summer, on the enemy's side of the river.|army.35 cmd|at.25 M.100
Blockade Runners|She's grey, low, and burns smokeless coal. She carries out cotton, and brings in rifles and corsets.|Bdock.3 navy.15|gold.250 nt.10
The Thing Itself|One can call it by twenty fine names. It'll still be there in the morning, and it'll have to be ended by somebody.|stab.3|KLUM""",
"GCL": """
Fourteen Days over the Mountains|He led an army of plainsmen over an icy pass in the rain. They arrived without horses or boots, and won.|free cmd|at.25 pr.10
The Bridge at Boyacá|It's a small bridge, over a small stream. A country has walked over it.|army.25|at.15 M.100
A Senate for Life|He admires the Romans, distrusts elections, and has written a constitution with room for one great man.|union|A.150 L
The Quarrel of the Two Generals|One is the man of the laws, and the other the man of the lance. They were friends.|stab.3|D.150 L
The Dream of Angostura|Three countries were poured into one bell, and it hasn't cracked yet.|z45 power|KVAL""",
"AZL": """
The White Place of Herons|They set out from an island in the north, says the old book, and forgot where it lay. We've found it.|free|pr.15 L
Two Hearts, One Shield|Grandmother prayed in two languages, and God answered in a third.|k8 stab.1|D.100 L
The Books That Weren't Burned|A handful are left, on deerskin, folded like a screen. We'll need people who can read them.|Btax.3|A.150 I
Water Rights|Who dug the ditch, and who drank from it first? It's the only law older than the land titles.|Bcourt.2|gold.150 A.75
The Sixth Sun|Five have gone out already. We intend to look after this one.|z35 stab.2|KXLD""",
}
