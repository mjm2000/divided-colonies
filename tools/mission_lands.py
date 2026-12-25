"""Mission texts of gen_missions.py: the land. One block per colonial region, four missions
each: Title | text | goals | rewards. Texts must fit settlers of any culture, so they speak
of the place and never of a colonist's nation.

goals:   oID hold province ID            dID.N own it with N development   nN hold N provinces of the region (n* all)
         xREGION.N hold N of another     gGOOD.N own N provinces producing it
         bTYPE.N   N provinces of the region with a building (dock trade tax prod man fort ship court)
         uN N provinces of the region follow the ruling culture    army.N navy.N regiments, ships
         ally.N  stab.N  tr.N treasury  inc.N income  adm.N dip.N mil.N technology  pres.N prestige
rewards: cREGION permanent claims        +ID one of each development       tID pID mID two of one kind
         gold.N  A.N D.N M.N power  pr.N prestige  st stability  L legitimacy or tradition  at.N nt.N army, navy tradition
         col settlers for 20 years       K+letters: a lasting modifier named after the mission, see gen_missions.py
"""
LANDS = {
"acadia": """
Sluices in the Salt Marsh|The tide here is the highest in the world. Dykes with a wooden valve let the marsh drain and keep the sea out, and turn mud into the best hay on the coast.|n4|t984 pr.5
The Harbour of the Basin|A narrow gut leads from the bay into a basin where a whole fleet could hide. Everyone who wants this land comes for the harbour first.|d983.12 bdock.1|+983 nt.10
The Fortress of the Cape|Whoever holds the cape at the gulf's mouth closes the great river behind him. It needs stone walls, and somebody has to bring the stone.|o982 bfort.1|p982 cnewfoundland cnewbrunswick
Between Two Empires|Our hay fed every garrison that ever marched past, and none of them asked whose side we were on. From now on they will ask first.|n* army.12 stab.1|KFU""",
"newbrunswick": """
Up the River from the Fog|The mouth of the river is all fog and tide, and falls that run backwards twice a day. Behind them lie a hundred miles of meadows.|n3|m2570 pr.5
Masts for Every Navy|White pines a hundred feet high stand along the river, and there's no navy that does not need masts.|gnaval_supplies.2 bprod.1|gold.75 nt.5
The Portage Road|A road from the bay to the great river keeps us in touch with the world when the ice closes the gulf.|o2571 btrade.1|clowercanada A.50
Shipyards of the Bay|Where the logs come down, we lay the keels: first fishing boats, then ships that go round the world.|bship.1 navy.10|KNP""",
"newfoundland": """
Cod|They used to let down baskets and pull them up full. Nobody has seen the bottom of the banks yet, and everybody wants to try.|n* gfish.2|gold.75 pr.5
To Stay the Winter|For a hundred years people fished here in the summer and went home. Those who stay need gardens, a church, and a stubborn turn of mind.|u2 stab.1|+980 col
The Narrows|One chain across the narrows shuts the harbour, and a battery on the hill opens an argument with anyone outside it.|bdock.1 bfort.1|nt.10 cacadia
Lords of the Banks|Every fishing fleet of Europe dries its catch on somebody's beach. It is our beach.|navy.15 btrade.1|KTN""",
"lowercanada": """
The Rock over the River|Where the great river narrows, a cliff looks down on every ship. Every map of this country begins here.|d994.15 bfort.1|+994 cuppercanada
Ribbon Farms|Each farm is a strip a few yards wide and a mile long, so that everyone has a piece of the river and a neighbour within shouting distance.|n12 u6|t992 t990 col
The Fur Fair|In June the canoes come down from the lakes, and for a week the island at the rapids trades, drinks, and makes peace.|gfur.6 btrade.2|gold.150 D.50
The Country of the River|Ice for five months, floods for one, and mosquitoes for the rest. Those who love it can't explain why.|n* stab.1|KMU""",
"uppercanada": """
The Carrying Place|Between two lakes the canoes must be carried, and there the town will be.|d989.10|+989 pr.5
Around the Great Falls|You can hear the water a day before you see it. A road around the falls opens the upper lakes to trade.|o987 btrade.1|gold.100 cohio
Loyal Townships|Surveyors have ruled the forest into squares. Refugees from every war of the south are asking for one.|n10 u5|col A.50
Ships on Sweet Water|There are no whales, no tides and no salt in these seas, but there are enemies on the other shore.|n14 army.15|KDF""",
"ruperts_land": """
The Bay of Ice|For ten weeks a year ships can enter the bay. The rest of the time we are alone with the wind.|n6|pr.5 gold.50
Skins for Kettles|A kettle, a blanket, a gun: the price of each is marked in beaver on a board at the factory gate.|gfur.8|gold.150 D.50
Rivers That Run North|From the bay the rivers lead to the mountains, for those who can paddle against them for two months.|n15|coregon cuppercanada
The Company of the North|A charter gives us all the land whose waters run into the bay. Nobody at the signing had any idea how much that was.|n22 btrade.2|KTC""",
"greenland": """
Hvalsey's Empty Church|The last thing anybody wrote down about the old settlement was a wedding. The church still stands, without its roof.|n1|pr.10
Walrus Ivory|Tusks from the northern hunting grounds once paid the tithe to Rome. They would still fetch a price.|n* gfish.1|gold.100 +1104
Hay for the Winter|The Norse died here, some say, because they would keep cows. We shall keep a few cows, and also learn to eat seal.|d1104.8 stab.1|+1105 D.50
The Way Back to Vinland|From the west coast, a south wind and three days bring a ship to a shore with trees on it.|navy.8 dip.8|cnewfoundland KNC""",
"maine": """
Smoke in the Fog|The fishing stages came first, then the smokehouses, then the wives, who had opinions about both.|n3|gold.50 pr.5
The King's Arrow|Three cuts of the axe in the bark mark a pine for the navy. The people here have learned to cut it down at night.|gnaval_supplies.2 bprod.1|p2013 nt.5
The Eastern Frontier|On every map the border runs along a different river. We'll put posts on the farthest one.|n5 army.8|cnewbrunswick M.50
Launching Day|The whole town comes to see a ship go down the ways, and half of it owns a share in her.|bship.1 navy.10|KNB""",
"newhampshire": """
Strawbery Banke|A small harbour with a deep river, and strawberries down to the waterline. It will do for a beginning.|n2|t970 pr.5
Mast Road|Forty yoke of oxen drag one trunk to the water, and the road must be straight, because the trunk will not bend.|gnaval_supplies.1 bprod.1|gold.75 nt.5
Through the Notch|There is one gap in the white mountains, and the wind blows through it hard enough to lift a man off his horse.|n*|cmaine cvermont
Live Free|There's little soil and much granite, and nobody has ever managed to tell these people what to do.|stab.1 u2 army.8|KAU""",
"vermont": """
A Road over the Green Mountains|Two states claim the grants, and both send sheriffs. The settlers have cut a switch for each.|n2|m969 pr.5
The Fort by the Lake|There's a dawn, an open gate and a sleeping garrison. Such a chance does not come twice.|bfort.1 army.6|at.10 cnewyork
Sugar in March|When the nights freeze and the days thaw, the trees can be tapped. It beats buying sugar from the islands.|n* u2|t2563 gold.50
Neither One nor the Other|Our neighbours have both offered to protect us from each other. We'll govern ourselves, thank you.|stab.2 ally.1|KUR""",
"massachusetts": """
The Town on Three Hills|A peninsula joined to the shore by one thin neck, with a spring of good water. The hills will be used to fill in the coves.|d968.15|+968 cconnecticut
A Schoolhouse in Every Town|Fifty households must keep a teacher. That old deceiver, the law says, wants people ignorant.|u3 btax.1|A.75 I pr.5
Fish and Timber|The sacred cod hangs in the assembly, carved in wood, because without it there would be no assembly.|gfish.2 bdock.1|gold.100 cmaine
The Hub|Its citizens call it the hub of the universe. They're wrong, but they sail to all parts of it.|d968.25 navy.15|KTI""",
"rhodeisland": """
Bought, Not Taken|The first settlers paid for this land, and wrote down that they had. It's an unusual thing to have done.|n1 stab.1|t967 pr.10
The Lively Experiment|A state where nobody asks a man how he prays: the neighbours call it a sewer, and send us their best people.|d967.12|A.50 D.50
The Harbour of the Island|Smaller than a day's ride from end to end, and yet every captain knows our harbour.|bdock.1 navy.8|gold.75 cconnecticut
Too Small to Be Bullied|Everyone else is bigger, so we must be quicker, richer, and first to sign or last.|d967.18 ally.1|KTV""",
"connecticut": """
Three Towns on the Long River|They walked here through the woods with their cattle, and planted three towns where the river bends.|n*|t2010 pr.5
The Fundamental Orders|Before there was a government, there was a paper that said what it could not do.|stab.1 u2|L A.50
The Oak and the Charter|When they came to take back our charter, the candles went out. The charter spent some years in an oak.|army.6 dip.10|pr.10 crhodeisland
Pedlars|With a pack full of tinware, clocks, and wooden nutmegs, our people are found wherever there is a door to knock on.|btrade.1 d2010.15|KTD""",
"newyork": """
The Island at the River's Mouth|It has the best harbour on the coast, and was bought, they say, for sixty guilders. The sellers thought the buyers were simple.|d965.15 bdock.1|+965 cjersey
Up the North River|The river is deep as far as the highlands, and the manors along it are big enough to have weather of their own.|n7|t961 m963 cvermont
The Longhouse|Five nations live under one roof between the lakes. No one has ever ruled this land without their leave.|o960 o964 dip.10|D.75 gold.75
Where the Money Is|There was a wall across the end of the island once. The wall is gone, and the street is full of brokers.|d965.25 btrade.2 inc.15|KTT""",
"jersey": """
Between Two Rivers|There's a great city to come at either end of us, and we shall have to feed them both.|n*|t962 pr.5
Bog Iron|The red mud of the pine barrens can be smelted into iron, if one is patient and doesn't mind the mosquitoes.|bprod.1 d962.10|p2639 gold.50
The Crossroads|Every army on this coast must march through here, and most of them stay for dinner.|bfort.1 army.8|at.10 cpennsylvania cnewyork
Gardens for the Cities|Peaches, tomatoes, and cider: carts leave before midnight to be at the market by dawn.|d2639.15 btrade.1|KXD""",
"delaware": """
The Valley of Swans|Its first settlers stayed one year, and quarrelled over a tin plate. The next ones brought better manners.|n1|t957 pr.5
Log Cabins|Notch the logs, lay them crosswise, fill the cracks with clay. The whole continent will learn it from us.|u1 d957.8|col pr.5
Mills on the Brandywine|The creek falls steeply to the tide, and turns a wheel every few hundred yards. We grind flour, and later powder.|bprod.1 d957.12|p957 gold.75
The First to Sign|When a thing has to be decided, small countries can't afford to be last.|stab.1 ally.1 d957.15|KVP""",
"pennsylvania": """
A City Laid Out in Squares|Four squares for gardens, a fifth for the town hall, streets named after trees. It's the first city here that was drawn before it was built.|d956.15|+956 cdelaware
Under the Elm|They say a treaty was made here without an oath, and that it was never broken as long as the people who made it lived.|stab.1 dip.10|D.75 pr.10
Penn's Woods, Everyone's Wheat|Farmers from the Rhine, preachers without collars, and red barns bigger than churches. Here is the continent's bread.|n7 u3|t2023 t955 col
The Forks of the Ohio|Two rivers make a third, and the third goes to the gulf. The man who builds a fort at the forks may start a war.|o954 bfort.1 army.12|cohio KDP""",
"maryland": """
The Bay of Oysters|The bay has more coastline than a kingdom, and one can walk across parts of it on oysters.|n2 bdock.1|t953 pr.5
An Act of Toleration|No person shall be troubled for religion: the law was passed by people who had been.|stab.1 u1|D.50 A.50
Drawing the Line|Two surveyors with a brass instrument have been four years in the woods, and there is a stone at every mile.|n*|cdelaware cvirginia A.50
Fast Schooners|Long, low, with raked masts, and never quite where the customs officer is looking.|bship.1 navy.12|KNT""",
"virginia": """
Swamp, Fever, and Tobacco|The first town was built on a marsh with bad water. Then someone planted a sweeter leaf, and everyone forgave the marsh.|gtobacco.2 n5|gold.100 pr.5
Great Houses on the Tidewater|Every planter has his own wharf, so there are no towns, only houses with a view of their debts.|bprod.2 d950.12|p950 L
Over the Blue Ridge|A party of gentlemen rode to the top of the mountains, drank to the valley beyond, and buried a bottle with the claim in it.|n12|cohio cmaryland col
Mother of States|So many governments have been thought out on these verandas that we may as well supply the rest of the continent.|n16 stab.2 pres.25|KLR""",
"northcarolina": """
The Lost Colony|One word is carved in a post, and there's no one here. We'll find out what became of them, or do better.|o2547|pr.10 t2547
Graveyard of the Ships|The outer banks shift under every storm. We need pilots, lamps, and fewer people hanging lamps on horses.|bdock.1 navy.6|nt.10 gold.50
Tar on Their Heels|From the long-leaf pines come tar, pitch and turpentine, and they stick to everything, the name included.|gtobacco.4 bprod.2|gold.125 cvirginia
A Vale of Humility|We lie between two mountains of conceit, as the saying goes, and we wish them both joy of it.|n12 u5|KUB""",
"southcarolina": """
Where Two Rivers Meet to Form the Ocean|The town at the point is sure that they do. It has a sea wall, a season, and a very good opinion of itself.|d2542.10 bdock.1|+2542 pr.5
Rice and Indigo|Tide gates flood the fields and drain them again. The knowledge came with the people who were brought here to do the work.|btax.1 bprod.1|gold.125 p932
Walls of Palmetto Logs|A cannonball does not break a palmetto log. It sinks in and stays, like a guest.|bfort.1 army.10|at.10 cgeorgia
The Back Country|Upriver live people who never see the coast, pay its taxes, and have started to ask why.|n* stab.1|KPL""",
"georgia": """
The Bluff above the River|Forty feet of sand above the river, with four squares marked out by string. It was meant to be a colony without debtors.|o929 btax.1|t929 pr.5
A Wall against the South|Between us and the next empire there is one river, some islands, and a lot of alligators.|bfort.1 army.10|cflorida at.5
King Cotton's Land|The soil inland is black, and it seems to have been waiting for one crop only.|gcotton.4 n10|gold.150 p925
The Road to the Great River|From the mountains to the Yazoo the land has been sold four times over. Now we must go and look at it.|n16|clouisiana KPM""",
"florida": """
The Oldest Town|There's a fort of shell stone that has never been taken. Cannonballs stick in it like raisins in dough.|o2533 bfort.1|+2533 at.5
The Gulf Harbours|The bays on the gulf side are deep, warm, and visited by hurricanes and pirates in turn.|bdock.2 n7|cgeorgia nt.5
Oranges|The first seeds came in somebody's pocket. Now there are wild groves where nobody ever lived.|bprod.1 stab.1|t2535 gold.75
Through the Everglades|A river fifty miles wide and a foot deep, full of grass. Those who fled there have never signed any peace.|n* army.12|KFC""",
"ohio": """
The Beautiful River|A flatboat needs no wind and no sail, only somebody to push it off, and a river that wants to go west.|n8|col pr.5
The Fort at the Strait|Between two lakes the water narrows to a strait. Every canoe with furs passes under the guns, and pays its respects.|o4898 bfort.1|gold.100 cuppercanada
Mounds of a Vanished City|There was a city here larger than London was then, and nobody can tell us its name. We plough around the great mound.|o917 stab.1|pr.10 t917
Corn, Hogs, and Townships|A mile square, thirty-six to the township, and one of them for the school. By now the trees know their numbers.|n20 u8|KDM""",
"louisiana": """
A Crescent in the Mud|Below sea level and above all others in cooking: a town in the river's last bend is a bad idea that has to be had.|d2516.12 bdock.1|+2516 pr.5
Father of Waters|Whoever holds the river's mouth has a hand in the pocket of everyone upstream.|btrade.2 n15|gold.150 cohio
The Trading Post at the Confluence|Two brown rivers meet, and a warehouse on the bluff will outfit everyone who goes up the muddier one.|n25 gfur.4|D.75 ctexas
A Sea of Grass|From here to the mountains there's not a tree to hang a sign on. We'll need new words, and better ploughs.|n40|KCH""",
"texas": """
Between the Rivers|A map shows two rivers with nothing between them. The herds, the Comanche and the wind would like to discuss this.|n5|pr.5 col
Missions by the Spring|Five old missions stand along one clear stream, with their ditches still running. A town can live on that.|d2497.8 btax.1|t2497 A.50
Longhorns|Left alone for a century, the cattle became something else: all horn and temper, and free to whoever can hold them.|ggrain.3 bprod.1|gold.125 at.5
Riders against the Horse Lords|The empire of the plains takes tribute from both sides. A company of rangers would be a start.|n14 army.12|cnew_mexico KAX""",
"new_mexico": """
Villages of the Rio Arriba|The villages were here before any crown was. They have learned to nod politely to each governor.|o880 n4|t880 pr.5
The Trail and the Caravan|Eight hundred miles of dust end in a plaza where mules are unloaded and prices tripled.|btrade.1 n6|gold.125 D.50
After the Revolt|Once, in a single August, the villages rose together and drove everyone out. We'll rule as people who remember it.|stab.2 bcourt.1|KUL
Salt, Silver, and Turquoise|The old lakes give salt, the hills blue stone. The silver is always one range farther on.|gsalt.2 bprod.1|gold.100 ctexas ccalifornia""",
"california": """
The Bay behind the Fog|Ships sailed past it for two hundred years and noted only fog. Behind it lies a harbour for all the navies in the world.|d4637.12 bdock.1|+4637 pr.10
The Royal Road|There's a day's ride between one mission and the next, with mustard sown along the way so that no one gets lost.|n10 btax.1|t868 t2476 L
The Great Valley|Four hundred miles long, flooded in the spring and golden in the summer: it only needs ditches.|ggrain.4 n16|col coregon
The Edge of the Map|There's no more west. What's left to do is build on the last of it, and look across the water.|n24 navy.12|KCT""",
"oregon": """
Over the Bar|The river throws its sand at the ocean, and the ocean throws it back. In between lies the worst harbour mouth on earth.|o873 navy.5|nt.10 pr.5
Fort on the Great River|A stockade, an orchard and a sawmill: the factor rules a land the size of a kingdom, with thirty clerks.|btrade.1 gfur.4|gold.100 D.50
The Trail's End|Two thousand miles they walked beside the wagon, for land where the rain comes sideways and everything grows.|n12 u4|col calaska
The Country of Big Trees|It takes ten men with joined hands to span one, and there are enough of them to fence the moon.|n20 bship.1|KBN""",
"alaska": """
Sea Otter|A pelt with a million hairs to the inch sells for a year's wages in Canton. There used to be more of them.|gfur.3 n3|gold.150 pr.5
The Castle at Sitka|A wooden governor's house on a rock, with a piano, a library, and a lamp that serves as a lighthouse.|d2613.8 bdock.1|+2613 nt.5
Masters of the Kayak|No one alive hunts at sea as the island people do. We need them more than they need us, and it's time we acted like it.|stab.1 u1|D.75 A.50
The Great Land|It has mountains nobody has named, and more islands than names. On some days you can see the other continent.|n*|cruperts_land coregon KCP""",
"mexico": """
The City on the Lake|Built on the ruins of another, it sinks a little every year. Everything on this continent is still measured from its great square.|d852.25|+852 L
The Mint|The silver peso is taken in Canton, in Boston, and in Algiers. It's the one thing that we make that nobody argues with.|ggold.3 bprod.2|gold.250 D.50
The Road to the Gulf|Every army that has taken the capital came up the same road from the same coast. We'll look after that road.|o4583 bfort.2 army.20|at.10 cyucatan cnueva_extremadura
Heir to Two Empires|Corn and wheat, cathedral and pyramid. The country has buried its grandparents under its parents' house.|n36 stab.2|KXM""",
"guatemala": """
The Captain's City|Water destroyed the first capital, and earthquakes the second. The third is in a better place, we are told.|d841.15|+841 pr.5
Red from an Insect|An insect no bigger than a lentil lives on the cactus, and dyes the robes of cardinals.|bprod.1 gcocoa.3|gold.125 D.50
Loggers in the Mangroves|Woodcutters in the creeks say they obey nobody. They have been saying it with cannons.|o843 navy.8|cyucatan nt.5
Cities under the Trees|When the trees are cut back there's a staircase, and at its top, a door with a king carved above it.|o842 n*|KIP""",
"chiapas": """
Coast of the Best Cocoa|An emperor once took his tribute from this coast in beans, and drank them without sugar.|o2638 gcocoa.1|gold.75 pr.5
The Bishop's Protest|A bishop of this land once wrote down what he had seen done to its people. The book is still hard to read.|stab.1 btax.1|L A.50
The Narrow Waist|A hundred miles of flat land lie between two oceans. Someone always has a plan for it.|o2649 btrade.1|cguatemala gold.75
Highland Markets|Each village has its own weave, its own saint, and its own day to sell onions.|n* u2|KUT""",
"honduras": """
Silver above the Clouds|The mines lie up in the pine forest, and the mules know the way better than the inspectors.|o2640 bprod.1|gold.100 pr.5
Buccaneers' Bay|The islands off the coast have fed, watered and hidden three generations of pirates.|bdock.1 navy.8|nt.10 cnicaragua
Mahogany|A single trunk needs forty men and a flood. In London it becomes a sideboard.|gnaval_supplies.1 n4|gold.100 t840
The Deep Country|They named the coast for its depths, and were glad to be out of them. We are staying.|n* stab.1|KNU""",
"san_salvador": """
Land without a Rest|There's no empty land here, and no volcano that's asleep for good.|n1 u1|t839 pr.5
Blue Gold|Indigo stains the vats, the river, and the hands of everyone who works with it.|bprod.1 d839.12|gold.125 p839
The Father's Bell|A priest rang the bell of this parish for freedom, before anyone else on the isthmus had thought of it.|stab.1 army.6|L cguatemala chonduras
Small and Unwilling|We offered once to join a faraway union, so as not to be swallowed by a near one.|d839.18 ally.1|KAX""",
"nicaragua": """
Two Cities, One Quarrel|One city is for the old order and one for the new, and both have a cathedral. The capital had better be halfway.|o837 o2660|st pr.5
The Sweet Sea|There are sharks in the lake, islands with volcanoes, and a river that leads out to the other ocean, nearly.|bdock.1 d837.12|gold.75 t837
A Kingdom on the Mosquito Coast|The kings of the coast have been crowned with foreign crowns and paid in rum. They have never been conquered.|o838 dip.10|D.75 chonduras
The Other Route|Up the river, over the lake, and twelve miles by mule: more than one fortune hunter has drawn a canal on that map.|n* navy.12|ccosta_rica KTV""",
"costa_rica": """
The Poorest Governor|The governor has to dig his own garden. There's no silver here, and nobody to dig it if there were.|n2 u1|t836 pr.5
Black Beans in Bright Carts|Oxen with painted wheels bring the harvest down to the port, and every cart has its own chime.|btrade.1 d836.10|gold.100 p836
A Schoolmaster for a Soldier|What if a country simply had more teachers than sergeants? It would be a dreadful example to others.|stab.2 btax.1|A.100 pr.10
The Rich Coast After All|They called it rich, found nothing, and left. The volcano soil was under their feet.|n* inc.6|KDU""",
"newgalicia": """
Pearl of the West|The city of the west has a hospice, a horse market, and an opinion on the capital.|d854.12|+854 pr.5
Bells for the Silver Camps|Somebody found a vein in the ravine, and a town grew up around it before anyone had thought of a street.|ggold.1 bprod.1|gold.150 D.50
Galleons for Manila|Once a year a ship leaves the Pacific shore with silver, and another returns with silk, if it returns.|bdock.1 navy.8|nt.10 cnewnavarra
Ranchers of the Highlands|In the saddle by five, married in the saddle too, and the hat stays on for both.|n* army.12|KAX""",
"newnavarra": """
Missions of the Yaqui|The people of the river let the fathers in, on conditions. The conditions haven't changed.|o862 btax.1|t862 pr.5
The Pearl Gulf|The sea between the desert and the long peninsula hides pearls, whales, and very little water to drink.|o859 bdock.1|gold.100 ccalifornia
Sierra Silver|High in the canyons there's silver, and people who can run a deer to death. They don't care for the silver.|ggold.1 n6|gold.125 cnewbiscay
The Long Frontier|Our farthest fort is a day's ride from the next one, and a week from anybody who'd notice if it fell.|n* bfort.1 army.10|KFA""",
"newbiscay": """
Hides and Dust|It rains in August. We make everything out of leather, including the doors.|n2 gwool.1|gold.75 pr.5
Presidios|A line of forts from gulf to gulf, each with fifty men, forty horses and one cannon.|bfort.1 army.8|at.10 cnew_mexico
The Mother Lode|When the vein opened, the mine owner paved the way to church in silver for his daughter's christening.|bprod.1 inc.5|gold.150 p864
Lords of a Hundred Leagues|From the hacienda's roof one can see a great deal of land, and all of it's the hacienda.|n* u2|KMX""",
"nuevo_leon": """
Founded Three Times|Twice the settlers packed up and left. The third time they were too tired to.|n1|t2614 pr.5
Goats before Gold|There's no mine, no port, and no Indian villages to tax. We'll have to work, which has built odder places.|d2614.10 btax.1|A.75 gold.50
Under the Saddle Mountain|The mountain is shaped like a saddle, and the city under it like an account book.|bprod.1 d2614.15|p2614 cnuevo_santander cnueva_extremadura
City of Workshops|Beer, glass and iron: elsewhere they have ancestors, and here we have chimneys.|d2614.22 inc.10|KPB""",
"nuevo_santander": """
Twenty Towns in Seven Years|One stubborn count has planted twenty towns between the sierra and the gulf, and named most of them after relatives.|n* u1|t858 col
Salt from the Lagoon|The lagoon dries out each summer, and leaves the finest salt on the gulf.|btrade.1|gold.100 pr.5
Both Banks of the River|People here water their horses on one side and marry on the other. Someone will want to make it a border.|army.8 d2668.8|ctexas m2668
Smugglers and Gentlemen|A customs house was opened at the river's mouth. It has been a great help to the smugglers in telling the time.|bdock.1 navy.6|KTU""",
"nueva_extremadura": """
Vineyards in the Desert|There's a spring, a valley, and the oldest wine press on the continent.|n2|t861 pr.5
A Water Hole Apart|In this land one doesn't own fields but wells, and he who owns the wells owns the horizon.|btax.1 d861.8|gold.75 col
Raids by Moonlight|The full moon of September is called after the raiders, who like to see where they're going.|army.10 bfort.1|at.10 ctexas
The Great Estate|The largest estate in the world has its own army, its own coin, and no visitors.|n* bprod.1|KMF""",
"yucatan": """
White Roads|Straight white causeways run through the forest from city to city. They were old when the first ship arrived.|n5|t846 pr.5
Walls against the Corsairs|After the sixth sack, the town on the gulf voted for a wall. It has eight sides, and a gate for each excuse.|o845 bfort.1|+845 nt.5
The Speaking Cross|A cross has begun to speak, in Maya, and it has a good deal to say about landlords.|stab.2 u3|KUL
The Republic of Sisal and Salt|The mainland is far, the road is bad, and we have all we need, down to our own anthem.|n* ally.1|gold.150 cchiapas""",
"cuba": """
Key to the Gulf|The wind that carries the treasure fleets home passes this harbour. It's a key, and whoever holds it can lock the door.|d484.18 bfort.1|+484 nt.10
Smoke|The best leaf in the world grows in one red valley in the west. The rest of the world is trying to find out why.|gtobacco.2 bprod.1|gold.125 p4624
White Gold|A sugar mill eats a forest a year, and people faster than that. The cities it pays for are beautiful.|gsugar.3 bprod.2|gold.150 t485
Pearl of the Antilles|Every empire with a navy has offered to buy us. We are flattered, and armed.|n* navy.20|KTN""",
"hispaniola": """
The First City|It has the first cathedral, the first university, the first street and the first hangman of the New World.|d490.12|+490 pr.10
Brothers of the Coast|On an island like a turtle live hunters who smoke their meat on a frame, and rob ships between meals.|o489 navy.8|nt.10 ccuba
The Richest Plain on Earth|A few leagues of cane earn more than whole kingdoms. It is work done by people who are counted as cattle, and who can count too.|gsugar.5 bprod.2|gold.200 p4619
One Island|There's a mountain range down the middle, and two ways of telling the same story. One flag would be cheaper.|n* stab.2|KPA""",
"guyana": """
The Wild Coast|There's mud for a hundred miles, and rivers as wide as seas. Everyone who failed elsewhere has tried it here.|n4|pr.5 col
Polders in the Tropics|A sea wall, a sluice and a ditch turn the drowned coast into cane fields, for as long as somebody watches the sluice.|o2937 bprod.1|p2937 gold.100
The Lake of El Dorado|A man covered in gold dust bathes in a lake at the head of the river. Three expeditions have died of him.|o2931 n8|pr.10 gold.100
The Free Villages|Those who ran from the plantations have built towns in the forest, above the rapids, and they sign treaties as equals.|stab.1 n11 dip.12|KUB""",
"graopara": """
The Fort of the Nativity|One fort at the river's mouth, founded at Christmas, holds a door through which half a continent can be reached.|d748.12 bfort.1|+748 nt.5
Drugs of the Backlands|Cocoa, vanilla, sarsaparilla and turtle butter come down the river in canoes with forty paddlers.|gcocoa.3 btrade.1|gold.150 D.50
Meeting of the Waters|A black river and a white one run side by side for miles without mixing. The town is on the black one, where there are no flies.|o2934 n6|cguyana cmatogrosso
The River Sea|You can't see the other bank. Out on the water, for a while, one can't see the empire either.|n* navy.10|KTC""",
"maranhao": """
The Tiled City|The walls are covered with tiles against the damp, and the whole town looks like a good dinner service.|d749.12|+749 pr.5
Cotton for the Mills|Our cotton is short, strong, and first at the quay when there's a war somewhere else.|bprod.1 bdock.1|gold.125 p749
The Balaio|The basket weaver, the cowherd and the man who ran away have found that they have the same enemy.|stab.2 n4|L m2924
Palm Country|There's a palm for the roof, for the wall, for the oil, for the basket and for the shade to do it all in.|n*|cgraopara cpernambuco KPU""",
"pernambuco": """
Bridges over Two Rivers|A town of canals and bridges with a high view behind it. The founders quarrel over who built it first.|d755.15|+755 pr.5
Lords of the Mill|The master of the mill has a chapel, a cannon and a court. He bows to the governor if they meet on foot.|gsugar.3 bprod.2|gold.200 L
The Republic of the Palms|Up in the hills, those who escaped the mills hold a kingdom that has beaten thirty expeditions.|o2921 army.15|at.10 m2921
The Leather Coast|Behind the cane there's thorn, drought, and cattle. The herdsmen dress in leather, hat and all, like knights of a poor crusade.|n* gsugar.2|cbahia cmaranhao KPA""",
"bahia": """
Upper Town, Lower Town|Business is done at the harbour, and forgiven up on the cliff, where there is a church for every day of the year.|d756.18|+756 L
All the Saints, and Some Others|The saints in our churches have second names, older ones, that are sung with drums on the other side of town.|stab.1 u4|D.75 A.50
Whales in the Bay|They come each winter to calve. The lamps of the city, and the mortar of its walls, are made from them.|bdock.1 gtobacco.1|gold.125 nt.5
The Diamond Hills|Behind the coast rises a wall of mesas, with stones in the streams that sailors would kill for.|n8 bprod.2|cminasgerais cespirito_santo KPT""",
"espirito_santo": """
A Convent on a Rock|From the white convent on its rock one can see every sail for thirty miles. The friars say they're only admiring the view.|n1 bfort.1|+761 pr.5
The Forbidden Forest|No road may be cut from here to the mines, by order, so that nobody steals the gold. We'd like to see the order.|adm.12|cminasgerais gold.75
Coffee on the Slopes|Cut, burn, plant, and wait four years. Then the hillsides turn white in a single night.|bprod.1 d761.12|p761 gold.100
More than a Buffer|For two centuries we were the empty space between other people's provinces.|d761.18 inc.6|KXD""",
"rio": """
The Sugar Loaf|A granite tooth stands at the gate of the finest bay in the world. The first ships thought that the bay was a river.|d763.18 bfort.1|+763 pr.10
Port of the Mines|The gold has to leave by some harbour, and the clerks who weigh it have to live somewhere.|btrade.1 bdock.1|gold.150 cminasgerais
Aqueduct of the Carioca|Forty-two arches carry the mountain stream over the roofs, and the washerwomen have opinions about each of them.|d763.25 btax.1|t763 A.50
The Marvellous City|There are palaces below, shacks above, and music between them. The visitors only ask about the view.|d763.32 pres.30|KTL""",
"sao_paulo": """
The Flag Goes Inland|They walk for years, barefoot, behind a banner, and come back with gold, with captives, or not at all.|n4 army.8|cgoyaz cmatogrosso
The Plateau|Behind the wall of the coast range the air is cool, and nobody from the harbour comes to check on us.|o2896 u3|t2896 pr.5
Mule Fair at Sorocaba|Every year twenty thousand mules arrive from the south, and the whole plateau goes there to buy, bet and pray.|btrade.1 d764.10|gold.125 criograndedosul
Purple Earth|There's a red soil the Italians call purple, and it grows coffee as other lands grow weeds.|n* bprod.2|KDP""",
"minasgerais": """
Black Gold|The first nuggets were black outside. Biting through the skin made a poor man very careful of his teeth.|ggold.2 n4|gold.200 pr.5
The King's Fifth|A fifth of the gold belongs to the crown. Some of the wooden saints on the road weigh rather a lot.|bcourt.1 bprod.1|gold.150 A.50
The Little Cripple|He carves with the chisels tied to what is left of his hands, and the prophets he makes seem about to speak.|btax.1 d2899.14|pr.20 L
The Conspiracy of the Poets|Lawyers, priests and a man who pulls teeth meet by night, to talk about poetry, taxes, and a flag with a triangle.|stab.1 n*|KRX""",
"goyaz": """
The Old Devil's Trick|He set fire to a bowl of brandy and swore he'd burn the rivers unless they showed him the gold.|ggold.1 n4|gold.125 pr.5
Rivers North, Rivers South|From one hill here the water runs to the Amazon, to the Plate and to the Atlantic.|n7|cgraopara cbahia col
Drovers of the High Plain|Crooked trees, red dust, and a sky with nothing in front of it. The cattle like it.|bprod.1 stab.1|t758 m2919
The Middle of Everything|One day, someone says, the capital ought to be here, where nobody is, so that nobody can complain.|n* adm.18|KBD""",
"matogrosso": """
The Monsoon Boats|Five months by canoe from the plateau, over a hundred rapids, to a town where salt costs more than gold.|o2888|gold.125 pr.5
The Fort of the Prince|A stone fortress stands on a jungle river, a thousand miles from anyone who could be frightened by it.|bfort.1 army.8|at.10 cupper_peru
Water over the Land|For half the year the plain is a lake, and the cattle stand on islands and look thoughtful.|n7|t2881 col
River Riders|The people of the wet plains go to war on horseback and by canoe, often on the same day.|n* stab.1|cparaguay KAC""",
"riograndedosul": """
Horsemen of the South|A knife, a poncho, a gourd of bitter tea and a horse. All else is baggage.|n2 army.8|at.5 pr.5
Dried Beef|Salted, sun dried, and tough as a saddle, it feeds half the plantations of the continent.|bprod.1 bdock.1|gold.125 p2857
The Seven Missions|Red sandstone churches stand empty in the grass. The people who built them were given away in a treaty.|o2884 stab.1|curuguay L
The Farmers' War|Ragged, they call us. We held the plain for ten years, and moved our ships overland on wheels.|n* army.16|KAM""",
"colombia": """
Athens on the Plateau|It's cold, wet, and eight thousand feet up, with more poets than chimneys.|d825.18|+825 A.50
The Heroic City|There are eleven miles of wall, and a one-legged admiral once held it against the biggest fleet ever seen on this sea.|d828.12 bfort.1 navy.10|nt.10 +828
Green Fire|The emeralds come from holes in the black shale. The best have a garden inside them.|ggems.2 bprod.2|gold.200 D.50
Three Ranges, One River|From the coast to the capital it's a month by river and mule. Each valley has grown its own accent meanwhile.|n25 btrade.2|cvenezuela cquito KXI""",
"venezuela": """
The Red Roofs|Under the mountain lies a town of red roofs, chocolate cups, and young men who have read too many books.|d2807.12|+2807 pr.5
Great Cocoas|The planters of the coast bought their titles with cocoa beans, and are teased for it by people who sell beans too.|gcoffee.3 bdock.1|gold.150 L
Lancers of the Plains|They ride half naked, swim rivers beside their horses, and have never yet asked how many the enemy are.|n12 army.15|at.15 ccolombia
Liberators|When the news from Europe came late one April, the crowd on the square was asked whether it wanted the governor. It didn't.|n* stab.1 pres.25|cguyana KAR""",
"quito": """
A City on the Equator|It lies under a volcano, on the line that cuts the earth in two, and every church is full of gold leaf.|d820.15|+820 pr.5
The Measurers of the Earth|Scholars have come with a brass quadrant to find out what shape the world is. They stayed for ten years, and fell out.|adm.12 btax.1|A.100 pr.10
Shipyard of the South Sea|The wood of the gulf does not rot, and the ships built from it are older than their captains.|o819 bship.1|nt.15 cperu
The First Cry|One August night some gentlemen took over the government in a lady's drawing room. It lasted eighty days.|n* stab.1|ccolombia KIU""",
"peru": """
City of Kings|It never rains here, and the ladies cover all but one eye. It's from here that the whole South Sea was ruled.|d809.20|+809 L
The Navel of the World|The walls are fitted so that no knife can go between the stones. Whatever we build on top falls down first.|d808.15|pr.15 +808
Guano|A mountain of bird droppings on three waterless islands turns out to be worth more than the silver.|gfish.2 bdock.1|gold.200 t809
The Viceroy's Shadow|All roads, all lawyers and all grudges lead to the capital. We'll see whether a country can be made of that.|n22 stab.2|cupper_peru cchile KXL""",
"upper_peru": """
The Rich Hill|The red cone has eaten men for two hundred years, and there is still silver in it, and still a queue at the gate.|o795 bprod.1|gold.250 +795
Lake in the Sky|Reed boats sail on a lake at the height where other countries keep their snow.|o2831 n9|t2831 pr.5
Leaves to Chew|Without the leaf nobody could work up here, and without the work no one would need it.|bprod.2 stab.1|gold.125 cperu
A Coast of Our Own|A country should be able to smell the sea. We have a strip of desert in mind.|n* army.15|cchile KMF""",
"chile": """
Long and Narrow|One can see the mountains from the sea and the sea from the mountains, and never lose the way, only the patience.|n4|t2862 pr.5
The Unconquered South|For two hundred years the people beyond the river have beaten everyone. We hold a parliament with them, and bring gifts.|o784 army.12|at.15 D.50
Valley of Paradise|Ships fresh from the cape need water, wine, and new rigging, and they find them all on forty-two hills.|bdock.1 navy.12|gold.125 nt.5
By Reason or by Force|It's a good motto. We hope to use the first half more.|n* stab.1|cupper_peru cperu KNA""",
"la_plata": """
The City of Good Airs|Founded twice, and starved once. The river in front of it is the colour of a lion and nearly as friendly.|d778.18 bdock.1|+778 pr.5
Hides, Tallow, and Horizons|There are so many cattle that men kill one for its tongue, and leave the rest to the birds.|gwool.3 ggrain.4|gold.150 col
The Road to the Silver|North go mules, ox carts and letters. South comes the silver, and all that's written about it at customs.|o2836 o794|cupper_peru +2836
Civilisation and Barbarism|The city reads books, and the plains read hoofprints. One of the two will write the constitution.|n34 stab.2|curuguay cparaguay KMR""",
"uruguay": """
The Purple Land|There are low hills, clear streams, and a horseman on the skyline who's in no hurry to say whose side he is on.|n3|t772 pr.5
Smugglers' Colony|It lies across the river from the customs house, which has always been its whole point.|o2851 btrade.1|gold.100 D.50
The Walled Harbour|The best harbour on the river has a hill, a lantern, and a wall that has seen off better men than these.|d2850.12 bfort.1|+2850 nt.5
The Exodus of the People|When the army left, the people went with it, in carts, with their hens. A nation was counted on that road.|n* army.10|KUV""",
"paraguay": """
Mother of Cities|From this river bank they went out to found all the others, and then the others forgot to write.|d775.12|+775 pr.5
Reductions|In the old mission towns there were clocks, orchestras, and printing presses in the forest.|n4 btax.1|t2859 A.50
Green Gold|A bitter leaf, drunk through a silver straw from one cup by all present. One can't make war on a man while waiting for one's turn.|gtea.1 btrade.1|gold.125 D.50
An Island Surrounded by Land|Let the rest of the world quarrel. We'll shut the river, and see who misses whom.|n* army.15 stab.1|KFM""",
"new_south_wales": """
The Cove|A fleet looked for a green bay with cattle and found a dry one with none. Next door, however, was the best harbour on earth.|d1090.10 bdock.1|+1090 pr.5
Across the Blue Mountains|For twenty-five years every way over turned out to be a cliff. The trick is to follow the ridges.|n5|col cvictoria
On the Sheep's Back|One ram from Spain and a great deal of nothing in particular to eat, and the mills of Europe can't get enough.|bprod.1 gwool.1|gold.150 p1089
The Tyranny of Distance|A letter home takes eight months, and the answer is always to a question we've forgotten.|n* navy.8|cqueensland KCB""",
"victoria": """
A Good Place for a Village|A man in a small boat noted that this would be the place for a village, and gave some blankets for it.|o1087|t1087 pr.5
Gold in the Creek|Shepherds left their sheep, sailors their ships, and policemen the police. There's a nugget the size of a dog.|n2 bprod.1|gold.250 col
The Flag over the Stockade|The diggers have burned their licences, and swear by the southern stars to stand by each other.|stab.1 army.6|L csouth_australia
Marvellous, on Credit|Trams, towers and an opera house, all built in ten years and paid for by the next hundred.|d1087.18 inc.10|KXT""",
"queensland": """
The River of the Wreck|A boat blown five hundred miles off course found a river that the navy had missed twice.|o1094|t1094 pr.5
Coral|The reef is a thousand miles long, and has room for every ship that ever tried to cross it by night.|bdock.1 navy.6|nt.10 cnorthwest_territory
Overlanders|They drive the cattle a thousand miles to where the grass is said to be.|n8|gold.100 col
Sugar in the North|The cane grows higher than a man on a horse. So does the argument about who shall cut it.|n12 bprod.1|KPC""",
"south_australia": """
Free Settlers Only|There are no convicts here, and we mention it often.|n2 u1|A.75 pr.5
A City with a Garden round It|One square mile of streets and a belt of parks, all drawn by a colonel with a cough and no patience.|d1086.10|+1086 col
Copper and Vines|Miners dig on one side of the hill, and on the other, old believers from Silesia press the first wine.|bprod.1 btrade.1|gold.150 cvictoria
Goyder's Line|North of the line it doesn't rain enough for wheat. Everybody has been told, and everybody will find out.|n* stab.1|KDX""",
"western_australia": """
Black Swans|A river full of black swans: that settles an old argument among philosophers, and makes a pretty crest.|o1084|t1084 pr.5
The Wrecks of the Spice Ships|For two centuries ships bound for the islands ran on this coast in the dark. We'll put up a light.|bdock.1 navy.5|nt.10 gold.75
Rabbit-Proof|A fence from sea to sea was finished in the year the rabbits passed it.|n5|t2727 csouth_australia
The Golden Mile|A horse threw a shoe, and under it was the richest acre in the world. There's no water, so we will bring that too.|n* bprod.1|gold.200 KPC""",
"northwest_territory": """
Trepang Season|Each December the boats from Makassar arrive for sea slugs. They have been coming since long before us, and have good manners.|n2|gold.75 pr.5
Monsoon and Buffalo|There are two seasons, wet and dry, and in both of them something in the river would like to meet you.|n3 btax.1|t2729 col
The Back Door|The islands of the spices are four days off, and so are the people who might want to come the other way.|bdock.1 navy.10|nt.10 cqueensland
The Never-Never|Those who have once lived there, they say, can never leave, or never want to. It isn't clear which.|n* stab.1|KTN""",
"tasmania": """
The Island under the Wind|Below the last cape, the wind goes round the world and meets nobody until it gets to us.|n1|t1085 pr.5
Oil and Seal|There are whales in the estuary, so many that the governor can't sleep for the noise.|bdock.1 gfish.1|gold.125 nt.5
After the Black Line|They sent two thousand men across the island to drive its people into the sea. We won't put up a monument to it.|stab.2|L A.50
Apple Island|Orchards, stone bridges, and a roaring sea: it's a quiet country, with things it doesn't talk about.|n* bprod.1|cvictoria KBN""",
"new_zealand": """
The Long White Cloud|After a thousand miles of empty sea a cloud lies along the horizon, and doesn't move.|n2|pr.10 col
Two Texts of One Treaty|It has been signed by five hundred chiefs. In one language it says one thing, and in the other, another.|stab.1 dip.14|D.100 L
Kauri, Flax, and Whalebone|The trees are masts already, and the flax is rope. All that's missing is the ship.|bship.1 n4|gold.125 nt.5
The Fortress of Fern|Their earthworks have beaten regular troops with cannon three times. Our engineers are taking notes, in silence.|n* army.8|KFM""",
}
