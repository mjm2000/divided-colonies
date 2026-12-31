"""Texts of the colonial revolutions (gen_revolutions.py). No double quotes.
Keys: the mother country's temper (british, spanish, portuguese, french, dutch,
other) and what the colony lives from (mining, plantation, settler)."""

def six(british, spanish, portuguese, french, dutch, other):
    return dict(british=british, spanish=spanish, portuguese=portuguese, french=french, dutch=dutch, other=other)

def econ(mining, plantation, settler):
    return dict(mining=mining, plantation=plantation, settler=settler)

def here(who, *groups):
    """trigger: the mother country's temper and the colony's region, from the colony"""
    g = " ".join(f"province_group = {x}" for x in groups)
    return f"overlord = {{ dc_rev_{who} = yes }} capital_scope = {{ OR = {{ {g} }} }}"

def there(who, *groups):
    """the same, from the mother country (FROM: the colony)"""
    g = " ".join(f"province_group = {x}" for x in groups)
    return f"dc_rev_{who} = yes FROM = {{ capital_scope = {{ OR = {{ {g} }} }} }}"

PLATE = "OR = { colonial_region = colonial_la_plata colonial_region = colonial_uruguay colonial_region = colonial_paraguay }"

# 10: the mother country looks at the bill
BILL = six(
    "Parliament has seen the accounts, and it is not pleased. Regiments, forts and warships guard our colonies, and the taxpayer at home foots the bill while the colonist pays next to nothing.",
    "The crown's inspectors have returned from the Indies with a long report. Offices are sold, smugglers dine with governors, and a fortune that belongs to the king never reaches him. They recommend a thorough reform.",
    "The first minister lays the books before the king. The wealth of the empire comes from overseas, he says, and too much of it is lost on the way: to smugglers, to idle officials, and to colonists who have forgotten who protects them.",
    "The controller of finances reports that the treasury is all but empty. The nobility will not be taxed and the peasants cannot be. That leaves the colonies, which cost a great deal and pay very little.",
    "The directors in the capital have gone over the ledgers twice. The colony's defence is charged to the company, its profits are not, and the shareholders are asking questions.",
    "The treasury has reckoned up what our colonies cost to hold and what they pay. The two numbers are far apart.")
BILL_ECON = econ(
    "In [From.GetName] everything turns on the mines. We could raise the crown's share of every bar of metal, send our own men to collect it, and take back the offices the local families have come to think of as theirs.",
    "In [From.GetName] everything turns on the harvest. A royal company with the sole right to buy and ship it would fill our treasury at the planters' expense.",
    "[From.GetName] has no mines to tax. It has farmers, shipwrights, merchants and printers, and they are used to voting on their own taxes. A duty on paper, tea and glass would be simple to collect. It would also touch every household.")

# 11: the colony answers
PROTEST = six(
    "No taxation without representation! The words are chalked on doors and shouted from tavern tables. The assembly insists that only men we elected may tax us, as is the right of every subject of the crown.",
    "Long live the king, and death to bad government! The town councils have opened their doors to all citizens, and one after another they declare that a law which harms the people may be obeyed without being carried out.",
    "The town chambers send their complaints to the governor, and he does not answer. In back rooms men of letters pass around forbidden books, and ask why so rich a land should be so poor.",
    "In the salons and the lodges they speak of the rights of man. The colonial council refuses to enter the edict in its books, and says that we too should have a say in the laws we live under.",
    "The burghers have drawn up a memorial. Their grandfathers threw off a king over taxes less heavy than these, they write, and the company would do well to remember it.",
    "The leading citizens have met without the governor's leave, and have written down what is wrong with his government. It is a long list.")
PROTEST_ECON = econ(
    "In the mining towns the new collectors have been chased from their offices, and the scales they brought have been thrown down the shaft.",
    "The planters are in debt to the very merchants they must now sell to. In one port the company's warehouse burned in the night. Nobody saw anything.",
    "Merchants sign pledges to buy nothing from the mother country, women spin their own cloth, and a cargo of taxed goods has gone into the harbour.")

# 12: the mother country hears of it
ANSWER = six(
    "Petitions from our colonies pile up in Parliament. Some members say an Englishman's rights do not end at the water's edge. Most say that Parliament's word is law from one end of the empire to the other.",
    "The Council of the Indies has read the complaints of the town councils, and is shocked at their tone. Subjects are born to be silent and obey, says one minister, not to discuss the high affairs of government.",
    "The governor writes that debts long owed to the crown can no longer be collected without soldiers. He asks for instructions, and for soldiers.",
    "The minister of the navy reports open defiance in the colonial council. The philosophers in our own salons are on the colonists' side, and say so in print.",
    "The directors have received the burghers' memorial. A few of them admit, in private, that it is quite well argued.",
    "The governor reports meetings, pamphlets and broken windows. He believes a show of strength would settle the matter. His deputy believes the opposite.")

# 13: blood
BLOOD = six(
    "A crowd taunted a handful of redcoats outside the customs house: first with words, then with snow and stones. Somebody shouted, a musket went off, and then the rest. When the smoke cleared, five townsmen lay in the street.",
    "The dragoons rode into the square to break up an open meeting of the town. The people would not leave, and the officer gave the order. The bells of the cathedral rang all night.",
    "A plot was betrayed, and the troops came for the plotters at night. A crowd gathered to stop them, and was fired upon. Among the dead was a young officer well loved in the town.",
    "The governor's guard fired on a crowd before the council house. By morning the cockades of the dead were nailed to every door in the street.",
    "Company soldiers fired on burghers outside the weigh house. The company calls it a riot. The burghers had come with a letter.",
    "Soldiers fired into a crowd outside the governor's house. Each side says the other began it.")
BLOOD_ECON = econ(
    "The miners have put down their tools and are walking into the city by the thousand.",
    "On the plantations the masters are uneasy. They are angry at the soldiers, and afraid of who else may learn to be angry.",
    "A silversmith is already cutting an engraving of the scene, and riders are saddling their horses to carry it to the other colonies.")

# 14: news reaches the mother country
RECKONING = six(
    "The colonists call it a massacre. Our officers call it self-defence. Parliament wants an example made of somebody, and the only question is of whom.",
    "The viceroy's report speaks of a seditious mob. The bishop's letter speaks of dead children. Both ask the king to act at once.",
    "The governor asks leave to hang the ringleader, and to salt the ground where his house stood.",
    "All the capital talks of the killings. A play about them has been banned, and is therefore sold out.",
    "The shareholders read of the shooting in the morning paper, and the company's shares fell by noon.",
    "The dispatches from the colony make grim reading. Something must be done, and be seen to be done.")

# 15: the colony must decide
BREAK = six(
    "Delegates of the counties have met in a church, since the assembly house is locked. Gentlemen may cry peace, says one of them, but there is no peace. The militia is drilling on the common, and there is powder hidden in the barns.",
    "The town council has met in the open, and it has not gone home. The governor is a guest in his own palace. The men in the hall are lawyers, landowners, officers and priests, all born here, and none of them was ever trusted with high office for that very reason.",
    "Poets, priests and officers of the garrison have sworn an oath. They have a flag, a motto and a date. They are not sure that they have the people.",
    "The council has declared itself a national assembly. It has written a declaration of rights, and is now arguing over whom it applies to.",
    "The burghers have closed the gates and hung out the old prince's colours. They have the charter on the table, and they are reading the part about tyrants.",
    "The colony's leading men have come together to decide its future. They came armed.")
BREAK_ECON = econ(
    "The great mining families hesitate. They want the viceroy gone, but they fear the workers in their own mines more than they fear any king.",
    "The planters hesitate. They would be rid of their debts and of the company, but a war could set the whole countryside on fire.",
    "Farmers and merchants here have governed their own towns for generations. They would lose little by going on alone.")

# 16: the last petition, on the mother country's desk
OLIVE = six(
    "They send us an olive branch, signed by the very men who are buying muskets. They profess their loyalty to the king, and ask him to protect them from his own Parliament.",
    "They write that they are the most faithful of the king's vassals. They ask for equal seats, for free trade, and for offices open to those born overseas. They have written it at the head of an army.",
    "They ask that their land be a kingdom beside our own and no longer a colony below it. They ask it very politely.",
    "They ask for an assembly of their own, under our flag. Half of the council calls it treason, and the other half calls it reason.",
    "They propose a union of equals, each with its own estates, as our own provinces have it. It is hard to say why not.",
    "They ask to govern themselves at home, and to follow us abroad. They call it their last word.")

# 27: the war goes on (years after it began)
WEARY = six(
    "Another year, another army, another loan. We hold the ports, and the rebels hold everything else. The opposition rises to say that you cannot conquer a map.",
    "Expedition after expedition sails, and fever takes more men than the enemy does. The next army waits in the port to embark. It has not been paid, and it is beginning to talk politics.",
    "The rebels need only wait. We must send every man, ship and biscuit across an ocean, to hold a land larger than our own.",
    "Our best officers come home admiring the rebels. That is perhaps the most dangerous cargo our ships have ever carried.",
    "The war has cost more than the colony ever earned. The merchants have noticed, and they would rather trade with a free country than fight a poor one.",
    "The war across the ocean has no end in sight. The people are tired of it, and so is the treasury.")

# 40: the capital has fallen, or is about to
THRONE = six(
    "The unthinkable has happened: foreign soldiers are at the gates of our capital. The fleet still commands the sea, and the archives and the crown jewels are packed. The king could carry on the fight from the colonies, however long it takes.",
    "The enemy is upon the capital. He has a king of his own choosing in mind for us. The court argues all night in the palace: sail for the Indies, as the Portuguese would, or stay and share the people's fate?",
    "The enemy marches on the capital, and the fleet lies ready in the river. An old plan is taken out of a drawer: let the whole court, the ministries, the library and the treasury cross the ocean, and leave the invader an empty palace.",
    "The enemy is upon the capital, and the government packs its papers. There is another France across the ocean, some say, large, rich and unconquered.",
    "The water could not stop them this time. The enemy is upon the capital, and the ships are loading. We are a nation of the sea, say the captains. Where our ships are, there is our country.",
    "The enemy is upon the capital. Our ships are still ours, and so are our colonies. The court could leave tonight.")

# 47: a revolution at home
MIDNIGHT = six(
    "The crowd has broken the palace railings, and the guards would not fire. A frigate waits in the river with her lamps out. By dawn the king could be past the last fort, bound for colonies where they still drink his health.",
    "There are barricades in the capital, and a junta that signs its decrees without the royal seal. The Indies have sent word: they are loyal to the king, whatever they think of his ministers. The treasure fleet could carry a different cargo this year.",
    "The regiments have joined the people in the square. The old plan is taken out of its drawer once more: the court, the library and the treasury across the ocean. This time it is not an invader the palace would be left to.",
    "The assembly has declared itself the nation, and the king is a prisoner in all but name. A plain carriage stands at the side gate. Not to the frontier, where everyone would look for it, but to the coast. There is another country across the ocean where the lilies still fly.",
    "The patriots hold the town halls, and the militia wears their ribbons. The captains of the fleet are loyal, for tonight at least. Where our ships are, there is our country.",
    "The capital belongs to the revolution. The harbour does not, yet. Our colonies are far from all this, and a ship is ready to leave.")

# 41: ten years on
RETURN = six(
    "The storm in Europe has passed, and the old capital wants its king. But his ministers have grown used to wide rivers and low taxes, and the colonists have grown used to being the centre of an empire.",
    "The old capital has written a constitution in the king's absence, and demands that he come home and swear to it. It also demands that the Indies be what they were before. The Indies have read that part with care.",
    "The assembly in the old capital demands that the king return, and that this kingdom be made a colony once more. Here, where ten years of court life have made a city, they talk of nothing else.",
    "The old capital is ready to receive its court. The court is not sure that it is ready to leave. A generation has grown up that has never seen the old country.",
    "The old provinces ask when the government means to come home. The merchants here ask why it should.",
    "It has been ten years. The old capital waits for its ruler, and the new one waits to hear what it is to become.")

A, B, X, G, P, M, K = "american_territory", "brazilian_territory", "mexican_territory", "gran_colombian_territory", "peruvian_territory", "central_american_territory", "canadian_territory"
SPECIAL = {
    10: [
        (there("british", A), "h_america", "We have won the war for the continent, and the bill has come. Ten thousand regulars must stay in America to hold the frontier, and the ministry thinks it fair that [From.GetName] should pay a third of their keep. A small stamp on every newspaper, deed and pack of cards would do it. There are no mines in that country, but there are a great many lawyers."),
        (there("spanish", X, G, P), "h_indies", "The king's inspector has come back from [From.GetName]. He advises us to raise the sales tax, to make tobacco and brandy royal monopolies, and to replace officials born in the Indies with men from home. It will bring in millions. He adds that some grumbling is to be expected."),
        (there("portuguese", B), "h_brazil", "The gold of [From.GetName] is running out, but the crown's quota is not. The arrears stand at several tons. The minister proposes to collect them all at once, from every household, by force if need be. They call it the derrama."),
    ],
    11: [
        (here("british", A), "h_america", "In [Root.GetName] the stamp agents have resigned, some of them after a visit from the Sons of Liberty. Three hundred chests of taxed tea were thrown into the harbour by men dressed as natives, and nobody in the whole town can name one of them."),
        (here("spanish", G), "h_comuneros", "In the market a woman tore down the tax edict and trampled it, and the crowd carried her home in triumph. Now twenty thousand commoners march on the capital of [Root.GetName] with their articles in hand: no more monopolies, lower taxes, and offices for those born here."),
        (here("spanish", P), "h_peru", "In the highlands of [Root.GetName] a chief who claims the blood of the last Inca has seized the royal magistrate and put him on trial. The planters and lawyers of the coast hate the new taxes as much as he does. They are not sure they like his other ideas."),
        (here("portuguese", B), "h_brazil", "In the gold towns of [Root.GetName] a tooth-puller and cavalry ensign is telling everyone who will listen that this land could be free, and rich, and without a king. Liberty, even if late, says the motto on the flag his friends have drawn."),
    ],
    13: [
        (here("british", A), "h_america", "It was a cold March evening in [dc_rev_city.GetName]. A crowd pelted the sentry at the customs house with snow and oyster shells, a captain brought eight grenadiers to his aid, and somebody cried fire. Five men are dead, the first of them a sailor who had once been a slave. By morning the whole of [Root.GetName] calls it a massacre."),
        (here("spanish", X), "h_mexico", "In [dc_rev_city.GetName] the people crowded to the granary to ask for corn, and the garrison took it for an attack. The dead were laid out before the altar of the Virgin. A parish priest preached over them, and what he said has already been carried to every village in [Root.GetName]."),
        (here("portuguese", B), "h_brazil", "They hanged the ensign in [dc_rev_city.GetName], and set his head on a pole in the square as a warning. In the night somebody took it down. All over [Root.GetName] people who had thought him a fool now cross themselves at his name."),
    ],
    15: [
        (here("british", A), "h_america", "The militia of [Root.GetName] stood on a village green at dawn, and would not lay down its arms. By evening the regulars were in retreat, and every farm along the road was firing at them. The delegates have a paper before them. When in the course of human events, it begins. It only lacks their names."),
        (here("spanish", X), "h_mexico", "Before sunrise the priest rang the bell of his church, and the whole parish of [Root.GetName] came running. My children, he said, will you free yourselves? They have machetes, slings, and the banner of the Virgin. The landowners who had been plotting over chocolate are horrified to find a revolution already on the road."),
        (here("spanish", G), "h_colombia", "The patriots of [Root.GetName] had planned it carefully. They asked a Spanish merchant for the loan of a flower vase, knowing that he would refuse. He did, rudely, and by nightfall there was a riot, an open council, and a junta. A young officer from Caracas swears that he will not rest until the chains are broken."),
        (here("spanish", P), "h_peru", "[Root.GetName] is the heart of the empire, and its great families have the titles to prove it. They complain of the viceroy at breakfast, and dine with him. If this land is to be free, some say, somebody will have to come over the mountains and do it for us."),
        (here("french", "caribbean_territory"), "h_haiti", "The planters of [Root.GetName] talk of liberty, and so do their mulatto neighbours, who own land and may not vote. But at night there are drums in the hills. The enslaved, ten for every free man, have heard the word as well, and they mean something greater by it."),
        ("overlord = { dc_rev_spanish = yes } capital_scope = { " + PLATE + " }", "h_plate", "The redcoats came up the river, and it was not the viceroy who threw them out. He ran. It was the militia of [Root.GetName]. The people want to know what this is about, shouts the crowd in the rain outside the council house, and it hands out ribbons of blue and white."),
    ],
}

# 22: the appeal, as the other colonies hear it (FROM: the rebel; ROOT: a colony)
APPEAL = [
    ("overlord = { NOT = { culture_group = ROOT } }", "conquered",
     "Printed in our own language, a letter from [From.GetName] calls on us to join its revolution. You have been conquered into liberty, it says, if you act as you ought. Our people remember how they came under this crown, and love it little. But they remember these neighbours too, and the names they called our church and our law."),
    ("dc_rev_same_region = yes culture_group = FROM", "brothers",
     "A rider from [From.GetName] has brought a letter for our assembly. The cause of one colony is the cause of all, it says. They fight for us as much as for themselves, and if they are broken, our turn will come. Half of our young men are already looking for their muskets."),
    ("dc_rev_same_region = yes", "neighbours",
     "Our neighbours in [From.GetName] have risen, and they ask us to rise with them. We do not speak as they do, but we pay the same taxes to the same crown."),
    ("", "far",
     "A ship brings word that [From.GetName] has taken up arms against the mother country, and hopes that we will do the same. It is a long way off. We have met few of these people, and their quarrel is not quite ours."),
]

# 30: free (ROOT: the new nation)
FREEDOM = [
    ("colonial_parent = { dc_rev_british = yes }", "british", "They marched out between two lines of our men, and their band, it is said, played The World Turned Upside Down. The mother country has signed. [Root.GetName] takes its place among the powers of the earth."),
    ("colonial_parent = { dc_rev_spanish = yes }", "spanish", "The last fortress has struck the royal flag. Three hundred years are over. The liberator rides into the capital of [Root.GetName] under a rain of flowers, and tries not to think about what comes next."),
    ("colonial_parent = { dc_rev_portuguese = yes }", "portuguese", "Independence or death, was the cry, and it is independence. The last ships of the old kingdom sail out of the bay, and [Root.GetName] fires its guns to see them off."),
    ("colonial_parent = { dc_rev_french = yes }", "french", "The tricolour comes down, and somebody has torn a strip from it to make a flag of our own. [Root.GetName] is free, and has the rights of man to live up to."),
    ("", "other", "The mother country has let go. The bells of [Root.GetName] ring from morning until night, and in the assembly they are already arguing."),
]

# 50: juntas (ROOT: the colony, its overlord's capital in enemy hands)
def junta(who, where, suf, text):
    return (f"overlord = {{ dc_rev_{who} = yes }} capital_scope = {{ {where} }}", suf, text)
JUNTA_SPECIAL = [
    junta("spanish", f"province_group = {G}", "h_colombia", "The king is a prisoner, and a usurper sits in his palace. In [Root.GetName] the captain general stepped out on the balcony and asked the people if they wanted him to govern. No, they shouted. Then I do not want to either, he said. The council hall is now full of young men who have read too much, and one of them owns a very good horse."),
    junta("spanish", PLATE, "h_plate", "A frigate has brought the news that the old country is lost. If there is no king there can be no viceroy, say the lawyers of [Root.GetName], and power returns to the people it came from. It is raining on the square, and nobody goes home."),
    junta("spanish", f"province_group = {X}", "h_mexico", "The king is a prisoner. The town council of [Root.GetName] proposes to govern in his name, and the viceroy is tempted. The merchants from the old country are not, and they have hired armed men. In the villages the priests pray for the king, and for much else besides."),
    junta("spanish", f"province_group = {P}", "h_peru", "The king is a prisoner, but his viceroy is not, and he has an army. The great families of [Root.GetName] think of their mines, their titles, and the rising in the highlands a generation ago, and wonder whether this is really the moment."),
    junta("spanish", f"province_group = {M}", "h_central", "The king is a prisoner. The notables of [Root.GetName] suggest declaring independence themselves, to prevent the dreadful consequences if the people should do it first."),
    junta("portuguese", f"province_group = {B}", "h_brazil", "The court did not come. There had been a plan to bring the crown to [Root.GetName], and the palaces had been swept for it. Now Lisbon is in enemy hands, the king with it, and the towns ask who rules them."),
    junta("british", f"province_group = {A}", "h_america", "London has fallen. The assemblies of [Root.GetName] have always claimed that they answer to the king and not to Parliament. Now there is no Parliament, and nobody can find the king."),
]
JUNTA = [
    ("overlord = { dc_rev_british = yes }", "british", "The mother country's capital is in enemy hands, and no orders come. The governor of [Root.GetName] has called the assembly, since somebody has to vote the money for the militia. The assembly has begun by discussing what else it might vote on."),
    ("overlord = { dc_rev_spanish = yes }", "spanish", "The king is a prisoner, and his empire has no head. By the old laws power returns to the people when the throne is empty. The town council of [Root.GetName] has opened its doors to every citizen, to decide who shall hold it until he is back."),
    ("overlord = { dc_rev_portuguese = yes }", "portuguese", "The old kingdom is overrun, and the king did not take ship while he could. The town chambers of [Root.GetName] have met, and the garrison has not been told whom to obey."),
    ("overlord = { dc_rev_french = yes }", "french", "There are two governments in France, or none. Each has sent [Root.GetName] a commissioner with full powers, and they have arrested one another."),
    ("overlord = { dc_rev_dutch = yes }", "dutch", "The old country is overrun. A letter from the prince in exile orders [Root.GetName] to open its forts to his allies. A letter from the new government orders us to fire on them. The burghers would like to know who will pay the garrison."),
    ("", "other", "The mother country's capital has fallen, and no orders come. The governor of [Root.GetName] rules in the name of a government that may no longer exist, and everybody knows it."),
]

HOMES = {
    "en": ("Great Britain", "British"), "sc": ("Scotland", "Scottish"), "ie": ("Ireland", "Irish"), "wl": ("Wales", "Welsh"),
    "fr": ("France", "French"), "es": ("Spain", "Spanish"), "ct": ("Aragon", "Aragonese"), "bq": ("Navarre", "Navarrese"),
    "pt": ("Portugal", "Portuguese"), "nl": ("the Netherlands", "Dutch"), "de": ("Germany", "German"), "se": ("Sweden", "Swedish"),
    "dk": ("Denmark", "Danish"), "no": ("Norway", "Norwegian"), "fi": ("Finland", "Finnish"), "it": ("Italy", "Italian"),
    "pl": ("Poland", "Polish"), "ru": ("Russia", "Russian"), "cu": ("Courland", "Curonian"),
    "zh": ("China", "Chinese"), "ja": ("Japan", "Japanese"), "ko": ("Korea", "Korean"),
}
LANDS = {
    "american_territory": "America", "canadian_territory": "Canada", "gran_colombian_territory": "New Granada",
    "peruvian_territory": "Peru", "venezuelan_guyana": "Guyana", "brazilian_guyana": "Guiana", "brazilian_territory": "Brazil",
    "central_american_territory": "Central America", "australia_territory": "Australia", "caribbean_territory": "the Antilles",
    "mexican_territory": "Mexico", "plata": "the River Plate",
}
