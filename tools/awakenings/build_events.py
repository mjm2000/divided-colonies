"""The events. ev(id, title, text, picture, [(option, effects, ai weight, trigger)], trigger, yearly chance %, ...)"""

COLONY_OF = " any_subject_country = {{ is_colonial_nation_of = ROOT {0} }}"
TO_COLONIES = " every_subject_country = {{ limit = {{ is_colonial_nation_of = ROOT {0} }} {1} }}"
CITY = "is_city = yes"

# ------------------------------------------------------------ the Reformation
def reformation(ev, ident, mod, pmod, plant, loc):
    # name, province, years, faith, AI weight for patronage, picture, title, text
    R = [
        ("Huldrych Zwingli", 1869, 1519, 1545, "reformed", 90, "STREET_SPEECH", "Sausages in Zürich",
         "In the middle of Lent, a Zürich printer served smoked sausage to his tired workmen, and the people's priest Huldrych Zwingli defended him from the pulpit. If scripture does not command the fast, he asked, by what right does the bishop? Now he has set out sixty-seven articles, and invites anyone to refute them in public."),
        ("Martin Bucer", 75, 1523, 1550, "protestant", 80, "PROTESTANT_CATHOLIC_DEBATE", "Bucer in Straßburg",
         "Martin Bucer, a Dominican who left his order and married a nun, has come to Straßburg looking for shelter and has stayed to reform the city. He would rather argue all night than condemn a man, and believes Wittenberg and Zürich can still be brought to one table."),
        ("Olaus Petri", 1985, 1523, 1550, "protestant", 85, "RELIGION", "The Preacher from Örebro",
         "Olaus Petri, a blacksmith's son from Örebro, came home from Wittenberg with Luther's words still in his ears. He preaches in the common tongue, has married in open defiance of canon law, and is said to be putting the New Testament into Swedish."),
        ("Hans Tausen", 15, 1525, 1545, "protestant", 80, "STREET_SPEECH", "The Danish Luther",
         "Hans Tausen's prior locked him up for heresy, so he preached through the cell window. The townspeople of Viborg now guard him with weapons in hand, and when the churches were shut to him they broke down the doors."),
        ("Mikael Agricola", 27, 1535, 1560, "protestant", 85, "BIG_BOOK", "A Finnish ABC",
         "Mikael Agricola, a fisherman's son who studied under Luther, has written the first book ever printed in Finnish: an alphabet, with a catechism to read once you have learned it. He means to follow it with the whole New Testament."),
        ("Primož Trubar", 129, 1548, 1586, "protestant", 25, "BIG_BOOK", "Letters to the Slovenes",
         "The canon Primož Trubar has been driven from his pulpit, but not from his desk. His catechism is the first book printed in Slovene, and he opens it with a greeting nobody has used in print before: to all Slovenes."),
        ("Menno Simons", 100, 1536, 1561, "reformed", 25, "PRAYING", "The Hunted Shepherd",
         "After the horror at Münster, a Frisian priest named Menno Simons laid down his office to gather what was left of the peaceful Anabaptists. He teaches that the true church carries no sword. There is a price on his head, and men have died for giving him a bed."),
        ("Theodore Beza", 176, 1555, 1605, "reformed", 65, "PROTESTANT_CATHOLIC_DEBATE", "A Queen's Chaplain",
         "Calvin's right hand, Theodore Beza, has come over the mountains to Béarn. The church, he told a prince who threatened it, is an anvil that has worn out many hammers. The great ladies of the court already sing psalms in French."),
        ("Jacques Lefèvre d'Étaples", 183, 1521, 1537, "protestant", 20, "UNIVERSITY", "The Circle of Meaux",
         "The aged scholar Jacques Lefèvre has translated the Gospels into French, and the Bishop of Meaux has filled his pulpits with Lefèvre's pupils. Wool carders read Paul's letters aloud over their work. The Sorbonne smells Luther in every line."),
        ("Juan de Valdés", 121, 1534, 1541, "protestant", 10, "THEATRE", "The Gardens of Chiaia",
         "Every Sunday, in a villa above the bay of Naples, the Spanish exile Juan de Valdés talks with nobles, friars and poets about grace. He never attacks the Church. He only speaks as though it hardly mattered, and that worries the inquisitors far more."),
        ("Jan Laski", 262, 1556, 1560, "reformed", 50, "SEJM", "Laski Comes Home",
         "Jan Laski, nephew of a primate of Poland and friend of Erasmus, has spent his life organising churches for refugees in Emden and London. Now he has come home to do the same for his own country, and half the Sejm has turned out to hear him."),
        ("Péter Melius Juhász", 157, 1558, 1572, "reformed", 85, "PROTESTANT_CATHOLIC_DEBATE", "The Calvinist Rome",
         "Between the sultan and the emperor there is little left to protect a town but its faith. In Debrecen the young preacher Péter Melius Juhász debates all comers, writes hymns, prints books, and is turning the market town into a Calvinist Rome."),
        ("William Tyndale", 236, 1525, 1536, "protestant", 25, "BIG_BOOK", "The Boy that Driveth the Plough",
         "Bales of cloth landed at London hide a forbidden thing: the New Testament in English. Its translator, William Tyndale, once promised a learned man that a boy who drives the plough would know more of the scripture than he. The bishop is buying up copies to burn, which pays for the next printing."),
        ("William Bedell", 4120, 1629, 1642, "anglican", 45, "BIG_BOOK", "An Irish Bible",
         "Most clergy sent to Ireland cannot speak to their own parishioners. Bishop William Bedell has learned Irish, and has set scholars to work on the Old Testament in that tongue. Colleagues call it a waste of paper. Even his Catholic neighbours call him the best of the English."),
    ]
    for i, (who, prov, y0, y1, faith, ai, pic, title, text) in enumerate(R, 1):
        slug = f"ga_reformer_{i}"
        P = f"{prov} = {{ if = {{ limit = {{ NOT = {{ religion = {faith} }} religion_group = christian }} change_religion = {faith} }} "
        ev(f"ga_reform.{i}", title, text, pic, [
            (f"Give {who} a pulpit.", P + pmod("ga_revival", 15) + " }" + mod("ga_reformer_patron", 15) +
             f"define_advisor = {{ type = theologian name = \"{who}\" skill = 2 discount = yes religion = {faith} }} if = {{ limit = {{ religion = catholic }} add_papal_influence = -15 }}", ai),
            ("Let the scholars argue. Harm nobody.", P + " }" + " add_adm_power = 25", max(10, 60 - ai // 2)),
            ("Silence this heresy.", f"{prov} = {{ add_unrest = 5 }} add_prestige = 5" + mod("ga_reformer_silenced", 10), 100 - ai, "religion = catholic")],
           f"owns = {prov} is_religion_enabled = {faith} religion_group = christian is_year = {y0} NOT = {{ is_year = {y1} }}", 14, once="global")

    SCO = "owns = 248 religion_group = christian 248 = { OR = { culture = scottish culture = highland_scottish } }"
    ev("ga_reform.21", "The Reek of Patrick Hamilton",
       "Patrick Hamilton was twenty-four, of royal blood, and home from Marburg with Lutheran ideas. They burned him outside St Salvator's College. It took six hours in the wind and rain. An old servant of the archbishop gave this advice afterwards: if you must burn more of them, do it in cellars, for the reek of Patrick Hamilton has infected everyone it blew upon.",
       "RELIGIOUS_TURMOIL", [
        ("The law is the law.", "add_papal_influence = 10 248 = { add_unrest = 4 }", 70),
        ("There will be no more fires.", "add_stability = -1 random_owned_province = { limit = { area = lowlands_area religion = catholic } change_religion = protestant }", 30)],
       SCO + " religion = catholic is_religion_enabled = protestant is_year = 1528 NOT = { is_year = 1545 }", 25, once="global")
    ev("ga_reform.22", "Wishart and the Cardinal",
       "George Wishart preached in the plague-struck streets of Dundee, with a tutor named John Knox carrying a two-handed sword to guard him. Cardinal Beaton had Wishart strangled and burned, and watched from a cushioned window. Three months later, men came over the drawbridge with the stonemasons, killed the cardinal, and hung him from that same window.",
       "ASSASSINATION", [
        ("Storm the castle. Send Knox to the galleys.", "add_prestige = 5 add_papal_influence = 10" + mod("ga_reformer_silenced", 10), 60),
        ("Come to terms with the Castilians.", "add_stability = -1 random_owned_province = { limit = { area = lowlands_area religion = catholic } change_religion = reformed }", 40)],
       SCO + " religion = catholic is_religion_enabled = reformed is_year = 1546 NOT = { is_year = 1560 }", 30, once="global")
    ev("ga_reform.23", "The Reformation Parliament",
       "John Knox is home from Geneva, and he has not mellowed. One sermon at Perth emptied the friaries by nightfall. Now the Lords of the Congregation have filled Parliament. In a single day they have ended the pope's authority, and in four more they were handed a new Confession of Faith. As one lord said on voting for it, he would believe as his fathers believed.",
       "REFORM", [
        ("Knox shall have his Kirk.", "change_religion = reformed 248 = { change_religion = reformed } random_owned_province = { limit = { area = lowlands_area NOT = { religion = reformed } } change_religion = reformed } random_owned_province = { limit = { culture = scottish NOT = { religion = reformed } } change_religion = reformed }" +
         mod("ga_book_of_discipline", 25) + " define_advisor = { type = theologian name = \"John Knox\" skill = 3 discount = yes religion = reformed }", 85),
        ("A Reformation, but on the crown's terms.", "change_religion = protestant 248 = { change_religion = protestant } add_stability = -1" + mod("ga_kirk_bishops", 25), 10, "is_religion_enabled = protestant"),
        ("The old faith will stand.", "add_stability = -2 add_papal_influence = 25 248 = { spawn_rebels = { type = reformed_rebels size = 2 } } random_owned_province = { limit = { area = lowlands_area } spawn_rebels = { type = reformed_rebels size = 1 } }", 5)],
       SCO + " religion = catholic is_religion_enabled = reformed is_year = 1558 NOT = { is_year = 1600 } is_at_war = no", 30, once="global")
    ev("ga_reform.24", "God's Silly Vassal",
       "Andrew Melville took the king by the sleeve and told him to his face: you are God's silly vassal. There are two kings and two kingdoms in Scotland, he said, and in the kingdom of Christ, which is the Kirk, the king is not a lord nor a head, but a member. The king holds that without bishops he will soon have no crown.",
       "BAD_WITH_MONARCH", [
        ("Let presbyteries govern the Kirk.", mod("ga_presbytery", 40), 55),
        ("No bishop, no king!", mod("ga_kirk_bishops", 40) + " add_absolutism = 5", 45, "government = monarchy")],
       "owns = 248 religion = reformed 248 = { OR = { culture = scottish culture = highland_scottish } } is_year = 1575 NOT = { is_year = 1625 }", 20, once="global")
    ev("ga_reform.25", "A Stool at St Giles",
       "When the dean of St Giles opened the new prayer book, a market woman named Jenny Geddes is said to have thrown her stool at his head: dare you say Mass in my ear? By winter the whole country was in it. In Greyfriars Kirkyard nobles, ministers and commoners queued to sign a National Covenant against the innovations, some of them in their own blood.",
       "RELIGIOUS_TURMOIL", [
        ("Withdraw the prayer book.", "add_prestige = -10 lowlands_area = { limit = { owned_by = ROOT } add_unrest = -5 }" + mod("ga_covenant", 20), 45),
        ("Read it with pistols on the desk.", "add_stability = -1 248 = { spawn_rebels = { type = reformed_rebels size = 3 } } add_absolutism = 5", 55)],
       "owns = 248 248 = { religion = reformed OR = { culture = scottish culture = highland_scottish } } OR = { religion = anglican has_country_modifier = ga_kirk_bishops } is_year = 1625 NOT = { is_year = 1690 }", 15, once="global")

# ------------------------------------------------------------ dissenters
def dissent(ev, ident, mod, pmod, plant, loc):
    UK = "ga_british = yes ga_protestant = yes capital_scope = { continent = europe }"
    ev("ga_dissent.1", "Thomas Helwys Comes Home",
       "In an Amsterdam bakehouse, a band of English exiles concluded that infant baptism was no baptism at all, and began again. Now the lawyer Thomas Helwys has led some of them home, and sent the king a book. The king is a mortal man and not God, he wrote inside the cover, and has no power over the immortal souls of his subjects.",
       "STREET_SPEECH", [
        ("Send him to Newgate.", plant("baptist", "OR = { province_id = 236 province_id = 243 province_id = 4370 }") + " add_prestige = 3" + mod("ga_conventicle_act", 15), 65),
        ("Leave them to their streams and rivers.", plant("baptist", "OR = { province_id = 236 province_id = 243 province_id = 4370 }") + plant("baptist", "region = british_isles_region development = 10"), 35)],
       UK + " owns = 236 is_year = 1609 NOT = { is_year = 1700 }", 18, once="global")
    ev("ga_dissent.2", "Vision on Pendle Hill",
       "George Fox, a weaver's son in leather breeches, climbed Pendle Hill and saw a great people to be gathered. He tells them that Christ has come to teach his people himself, with no priest between. They sit in silence until someone is moved to speak, and sometimes shake when they do. A judge has mocked them as Quakers. They keep their hats on in front of him, too.",
       "PRAYING", [
        ("Tremble, then. But do it lawfully.", plant("quaker", "OR = { province_id = 247 province_id = 244 province_id = 245 }") + plant("quaker", "region = british_isles_region development = 16 NOT = { province_id = 236 }"), 35),
        ("Any man who will not swear an oath goes to gaol.", plant("quaker", "OR = { province_id = 247 province_id = 244 province_id = 245 }") + mod("ga_conventicle_act", 20), 65)],
       UK + " any_owned_province = { OR = { province_id = 247 province_id = 244 province_id = 245 } } is_year = 1650 NOT = { is_year = 1720 }", 25, once="global")
    ev("ga_dissent.3", "Quakers in the City",
       "They will not haggle, will not swear, and will not take off their hats. Yet in [ga_town.GetName] a child can be sent to a Quaker shop with a purse and come home with honest change. Friends have opened a meeting house near the exchange, and a surprising number of merchants have begun to attend.",
       "MERCHANTS_TALKING", [
        ("Honest neighbours are welcome.", "event_target:ga_town = { ga_gather = { faith = quaker } add_base_production = 1 } " + ident(4), 60),
        ("Nail the doors shut.", "add_stability = 1 event_target:ga_town = { add_unrest = 5 }", 25)],
       "ga_protestant = yes NOT = { religion = quaker } is_religion_enabled = quaker OR = { ga_british = yes ga_new_world_nation = yes } any_owned_province = { is_city = yes development = 12 ga_protestant = yes NOT = { religion = quaker } } NOT = { num_of_owned_provinces_with = { value = 4 religion = quaker } } OR = { NOT = { has_country_flag = ga_quaker_city } had_country_flag = { flag = ga_quaker_city days = 9000 } }", 5,
       immediate="hidden_effect = { clr_country_flag = ga_quaker_city set_country_flag = ga_quaker_city random_owned_province = { limit = { is_city = yes development = 12 ga_protestant = yes NOT = { religion = quaker } } save_event_target_as = ga_town } }")
    ev("ga_dissent.4", "The Holy Experiment",
       "The crown owed Admiral Penn sixteen thousand pounds, and has paid his Quaker son in forest. William Penn means to build a government there with no tithes, no militia and no established church, and to buy the land from the Lenape fairly before selling an acre of it. His advertisements are already circulating along the Rhine, in German.",
       "COLONIZATION", [
        ("There may be room there for such an experiment.",
         "every_owned_province = { limit = { colonial_region = colonial_pennsylvania is_city = yes } ga_gather = { faith = quaker } } random_owned_province = { limit = { colonial_region = colonial_pennsylvania } add_base_tax = 1 add_base_production = 2 add_base_manpower = 1 } random_owned_province = { limit = { OR = { colonial_region = colonial_delaware colonial_region = colonial_jersey } is_city = yes } ga_gather = { faith = quaker } }" + mod("ga_holy_experiment", 40) + ident(10), 90),
        ("Settlers, yes. Quaker laws, no.", "random_owned_province = { limit = { colonial_region = colonial_pennsylvania } add_base_tax = 1 } add_stability = 1", 10)],
       "ga_new_world_nation = yes ga_protestant = yes is_religion_enabled = quaker any_owned_province = { colonial_region = colonial_pennsylvania is_city = yes } is_year = 1675 NOT = { is_year = 1760 }", 30, once="global")
    ev("ga_dissent.5", "Mary Dyer Returns",
       "They banished Mary Dyer from the colony for being a Quaker, and she came back. They put a rope around her neck, hanged her two friends beside her, reprieved her and sent her away. She has come back again. My life not availeth me, she told the court, in comparison to the liberty of the truth. The drums are ready to drown out whatever she says next.",
       "RELIGIOUS_TURMOIL", [
        ("Hang her on Boston Common.", "add_stability = 1 add_prestige = -10 capital_scope = { add_unrest = 4 } " + plant("quaker", "is_capital = no") + ident(3), 60),
        ("Open the gate. Let her stay.", plant("quaker", "development = 5") + mod("ga_toleration", 25) + ident(6), 40)],
       "ga_new_world_nation = yes ga_new_england = yes ga_protestant = yes NOT = { religion = quaker } is_religion_enabled = quaker is_year = 1656 NOT = { is_year = 1720 }", 30, once="global")
    ev("ga_dissent.6", "Roger Williams in the Snow",
       "Roger Williams said the magistrate has no business with a man's soul, and that the king had no right to give away land that belonged to the Narragansett. The court voted to ship him to England. He walked out into a January blizzard instead. The Narragansett took him in, and on land he bought from them he has founded a town named Providence, for all who are distressed of conscience.",
       "COLONIZATION", [
        ("A lively experiment.", "967 = { if = { limit = { owned_by = ROOT is_city = yes } ga_gather = { faith = baptist } add_base_production = 1 } } if = { limit = { NOT = { owns = 967 } } random_owned_province = { limit = { is_city = yes ga_protestant = yes is_capital = no } ga_gather = { faith = baptist } } } add_country_modifier = { name = ga_toleration duration = 10950 }" + ident(8), 75),
        ("Rogues' Island. Keep them out.", "add_stability = 1 " + plant("baptist", "is_capital = no") + ident(3), 25)],
       "ga_new_world_nation = yes ga_new_england = yes ga_protestant = yes is_year = 1630 NOT = { is_year = 1700 }", 25, once="global")
    ev("ga_dissent.7", "The Edict of Torda",
       "Ferenc Dávid has been a Catholic priest, a Lutheran bishop and a Calvinist bishop, and has now argued his way to a God who is one and not three. At Torda the Diet did not burn him. It decreed instead that every congregation may keep the preacher it likes, that no one may be threatened for their teaching, and that faith is the gift of God.",
       "DEBATE_REPUBLICAN", [
        ("Faith is the gift of God.", "random_owned_province = { limit = { OR = { area = transylvania_area area = southern_transylvania_area } religion_group = christian is_city = yes } ga_gather = { faith = unitarian } } " + mod("ga_toleration", 40) + " add_prestige = 10", 85),
        ("The Trinity is not up for debate.", "add_stability = 1 random_owned_province = { limit = { OR = { area = transylvania_area area = southern_transylvania_area } } add_unrest = 6 }", 15)],
       "religion_group = christian any_owned_province = { OR = { area = transylvania_area area = southern_transylvania_area } religion_group = christian } is_religion_enabled = reformed is_year = 1566 NOT = { is_year = 1620 }", 25, once="global")
    ev("ga_dissent.8", "The Racovian Catechism",
       "In the little town of Raków, Polish Brethren who deny the Trinity run a school with a thousand pupils and a press that prints for all Europe. Nobles among them wear wooden swords, since a Christian may not kill. Their catechism, drawn from the papers of Fausto Sozzini, has been dedicated to the king of England, who has had it burned.",
       "UNIVERSITY", [
        ("The Commonwealth does not burn books.", "random_owned_province = { limit = { OR = { province_id = 259 province_id = 262 } religion_group = christian } ga_gather = { faith = unitarian } } change_innovativeness = 3", 45),
        ("Close the school. Banish the Arians.", "add_prestige = 5 add_papal_influence = 10 change_innovativeness = -2", 55)],
       "OR = { owns = 259 owns = 262 } religion_group = christian is_religion_enabled = unitarian is_year = 1600 NOT = { is_year = 1660 }", 15, once="global")
    ev("ga_dissent.9", "Toleration or Conformity",
       "Baptists baptise in rivers at night. Quakers fill the gaols and thank the gaolers. In Bedford a tinker named John Bunyan has been locked up for preaching without a licence, and is using the time to write a book about a pilgrim. Dissent has not gone away. Parliament must decide whether to live with it.",
       "COURT", [
        ("Pass an Act of Toleration.", mod("ga_toleration", 50) + " remove_country_modifier = ga_conventicle_act change_innovativeness = 2", 60),
        ("Enforce conformity.", mod("ga_conventicle_act", 30) + " add_absolutism = 3 add_church_power = 25" + TO_COLONIES.format("ga_new_world_nation = yes", plant("quaker", "development = 6").replace("ga_gather", "add_base_tax = 1 ga_gather")), 40)],
       UK + " any_owned_province = { ga_dissenting = yes } is_year = 1660 NOT = { has_country_modifier = ga_toleration }", 6, once="country")
    ev("ga_dissent.10", "John Woolman's Journey",
       "The tailor John Woolman was asked to write a bill of sale for an enslaved woman, and it has troubled him ever since. He walks from meeting to meeting in undyed clothes, sits with slaveholding Friends in their own parlours, and quietly insists on paying those who served him. The Yearly Meeting must now answer his question: can a Friend own another person?",
       "PRAYING", [
        ("No Friend may hold another in bondage.", mod("ga_antislavery_friends", 40) + " add_prestige = 15" + ident(8), 75),
        ("This is a matter for each household.", "add_stability = 1", 25)],
       "ga_new_world_nation = yes OR = { religion = quaker any_owned_province = { religion = quaker } } is_year = 1745 NOT = { is_year = 1800 }", 20, once="country")
    ev("ga_dissent.11", "Essex Street Chapel",
       "Theophilus Lindsey gave up a comfortable Anglican living because he could no longer pray to the Trinity, and opened a chapel in an auction room off the Strand. Benjamin Franklin came to the first service. So did the chemist Joseph Priestley, who has discovered a new kind of air and thinks reason may purify religion in much the same way.",
       "INVENTION", [
        ("Reason is no enemy of faith.", plant("unitarian", "OR = { province_id = 236 province_id = 4372 province_id = 244 }") + " change_innovativeness = 5", 50),
        ("Church and King for ever!", "add_stability = 1 random_owned_province = { limit = { province_id = 4372 } add_devastation = 5 } add_church_power = 25", 50)],
       UK + " is_year = 1770 NOT = { is_year = 1815 }", 18, once="global")
    ev("ga_dissent.12", "The Harvard Controversy",
       "The chair of divinity at Harvard has gone to a liberal, and the orthodox have walked out to found a seminary of their own. The oldest pulpits in Boston no longer mention the Trinity. As one wit has it, the new creed is the fatherhood of God, the brotherhood of man, and the neighbourhood of Boston.",
       "UNIVERSITY", [
        ("Let every church follow its reason.", plant("unitarian", "colonial_region = colonial_massachusetts") + " change_innovativeness = 4" + ident(8), 70),
        ("Stand by the faith of the founders.", mod("ga_old_light", 15) + " add_stability = 1", 30)],
       "ga_new_world_nation = yes ga_protestant = yes any_owned_province = { colonial_region = colonial_massachusetts is_city = yes NOT = { religion = unitarian } } is_year = 1785", 18, once="global")

# ------------------------------------------------------------ First Great Awakening
def revival(ev, ident, mod, pmod, plant, loc):
    NA = "ga_new_world_nation = yes ga_protestant = yes"
    ON = NA + " has_global_flag = ga_first_awakening"
    REV = " random_owned_province = { limit = { is_city = yes ga_protestant = yes NOT = { has_province_modifier = ga_revival } }" + pmod("ga_revival", 15) + " }"
    WINDOW = " is_year = 1735 NOT = { is_year = 1785 }"
    ev("ga_revival.1", "The First Great Awakening",
       [("ga_new_england = yes", "It began in Northampton, on the Connecticut River, where the scholarly Jonathan Edwards reads his sermons in a level voice, and people cry out in the pews. Shopkeepers talk of nothing but salvation. The town, he writes, never was so full of love, nor so full of joy, and yet so full of distress. Riders carry the news from village to village, and wherever it is told, it happens again."),
        ("", "News has come of strange scenes in the churches of [Root.GetName]. Sober farmers weep aloud. Young people sit up all night in prayer. Itinerant preachers with no parish speak in barns and orchards to crowds larger than most of our towns, telling each hearer that a dead faith inherited from their parents will not save them. They must be born again.")],
       "RELIGION", [
        ("A surprising work of God.", "set_global_flag = ga_first_awakening " + REV + REV + mod("ga_new_light", 15) + " add_liberty_desire = 5" + ident(12), 80),
        ("Calm heads and closed doors, please.", "set_global_flag = ga_first_awakening " + REV + mod("ga_old_light", 15) + ident(6), 20)],
       NA + " ga_north_america = yes is_year = 1730 num_of_cities = 2", 14, once="global", major=True)
    ev("ga_revival.2", "Whitefield Is Coming",
       [("owns = 956", "George Whitefield has one crossed eye and a voice that carries half a mile. In Philadelphia the printer Benjamin Franklin, a sceptic, paced out the edge of the crowd and reckoned thirty thousand could hear him. Franklin had resolved to give nothing. By the end he had emptied his pockets, copper, silver and gold. He prints the sermons now."),
        ("ga_new_england = yes", "When word came that George Whitefield would preach at Middletown, a farmer named Nathan Cole dropped his tools in the field and ran for his horse. From the ridge he saw what he took for fog rising off the river. It was dust, from hundreds of riders, all bound the same way. On Boston Common more people came to hear him than live in Boston."),
        ("ga_the_south = yes", "George Whitefield has come through Charleston on his way to his orphan house in Georgia. The bishop's commissary has put him on trial for preaching without the prayer book. Whitefield has simply gone outside and preached to everyone, field hands and planters together, and is openly telling slaveholders that God has a quarrel with them."),
        ("", "George Whitefield, the Grand Itinerant, has crossed the ocean again. No one alive has been seen and heard by so many people. Rich and poor, bound and free, every sort of Protestant stands in the same field, and for an hour they are one congregation. For many it is the first thing they have ever done together with the people of the next colony.")],
       "STREET_SPEECH", [
        ("Come, all of you, and hear him!", REV + REV + plant("baptist", "development = 4") + mod("ga_new_light", 20) + " add_liberty_desire = 5" + ident(15), 70),
        ("Let him preach, but not in our churches.", REV + " add_stability = 1" + ident(8), 25),
        ("Take up a subscription and sell the sermons.", "add_years_of_income = 0.25 change_innovativeness = 3" + REV + ident(10), 30, "capital_scope = { development = 12 }")],
       ON + " is_year = 1738 NOT = { is_year = 1771 }", 22, once="country")
    ev("ga_revival.3", "Old Lights and New Lights",
       "Gilbert Tennent has published a sermon called The Danger of an Unconverted Ministry, and everyone knows which ministers he means. In New London James Davenport had his followers burn their books, their wigs and finally their fine clothes in the street, and offered his own breeches. Congregations are splitting down the middle aisle. Old Lights want order. New Lights ask who gave them the right to it.",
       "PROTESTANT_CATHOLIC_DEBATE", [
        ("Congregations may judge their own ministers.", "add_stability = -1 " + plant("baptist", "is_capital = no") + mod("ga_new_light", 15) + " add_liberty_desire = 5" + ident(12), 55),
        ("Uphold the settled clergy.", "remove_country_modifier = ga_new_light" + mod("ga_old_light", 20) + ident(4), 35),
        ("Search for a middle way.", "add_adm_power = -50 add_stability = 1" + ident(8), 20)],
       ON + WINDOW, 16, once="country")
    ev("ga_revival.4", "Colleges for a New Clergy",
       [("OR = { owns = 962 owns = 2639 }", "William Tennent trained revival preachers in a log house in Neshaminy, and his enemies called it the Log College to shame him. The name has stuck, proudly. His pupils have now obtained a charter for a College of New Jersey, open to any person of any religious denomination whatsoever."),
        ("owns = 967", "Baptists have never trusted a learned ministry, having been fined and whipped by several. But the churches of Rhode Island have chartered a college, and written into it that no religious tests shall ever be admitted, and that all its members shall for ever enjoy full, free, absolute and uninterrupted liberty of conscience."),
        ("", "The old colleges will not ordain preachers who shout, so the revival is founding its own. They are drafty, poor and full of quarrelsome young men who have learned to argue from first principles. It has occurred to some of them that the same principles apply to governments.")],
       "UNIVERSITY", [
        ("Charter the college.", "add_treasury = -50 capital_scope = { add_base_production = 1 }" + mod("ga_log_colleges", 30) + ident(10), 75),
        ("One college is quite enough.", "add_stability = 1", 25)],
       ON + " is_year = 1740 NOT = { is_year = 1790 }", 14, once="country")
    ev("ga_revival.5", "Sandy Creek",
       "Shubal Stearns came south from Connecticut with sixteen people and settled at Sandy Creek. He is a small man with a piercing eye, and it is said that one look brought a young man to his knees by a peach tree. In seventeen years the sixteen have become forty-two churches. They sing, weep and shout, let women pray aloud, and do not wait for a licence from anyone.",
       "PRAYING", [
        ("From Sandy Creek the word went forth.", plant("baptist", "ga_frontier = yes") * 3 + plant("baptist", "") + mod("ga_new_light", 10) + ident(12), 70),
        ("Unlicensed preachers go to the county gaol.", plant("baptist", "ga_frontier = yes") * 2 + " random_owned_province = { limit = { religion = baptist } add_unrest = 5 }" + mod("ga_conventicle_act", 10) + ident(8), 30)],
       ON + " ga_the_south = yes is_year = 1750 NOT = { is_year = 1790 }", 22, once="country")
    ev("ga_revival.6", "The Parsons' Cause",
       "Virginia's parsons are paid in tobacco. When the crop failed the assembly had them paid in cheap paper instead, and the king struck the law down. At the damages hearing an unknown young lawyer named Patrick Henry rose, stumbled, then caught fire. A king who annuls good laws, he said, degenerates into a tyrant. There were murmurs of treason. The jury awarded the parson one penny.",
       "COURT", [
        ("One penny, and not a farthing more.", "add_liberty_desire = 10" + ident(12), 75),
        ("Pay the clergy what the king has ordered.", "add_treasury = -40 add_liberty_desire = -5", 25)],
       "ga_new_world_nation = yes ga_the_south = yes is_colonial_nation = yes religion = anglican colonial_parent = { religion = anglican } is_year = 1755 NOT = { is_year = 1785 }", 22, once="global")
    ev("ga_revival.7", "The Silver Bluff Church",
       "The revival said that every soul stands equal before God, and there were listeners who took it at its word. Along the Savannah River, enslaved men and women have gathered a Baptist church of their own, meeting before dawn and after dark. David George and George Liele preach there. Masters who hoped the gospel would teach obedience hear them singing about Moses.",
       "PRAYING", [
        ("Let them worship as they choose.", "random_owned_province = { limit = { is_city = yes OR = { colonial_region = colonial_georgia colonial_region = colonial_southcarolina } }" + pmod("ga_black_church", 50) + " ga_gather = { faith = baptist } } add_prestige = 5" + ident(6), 55),
        ("Forbid any gathering without a white overseer.", "random_owned_province = { limit = { is_city = yes OR = { colonial_region = colonial_georgia colonial_region = colonial_southcarolina } } add_unrest = 8 } add_prestige = -5", 45)],
       ON + " any_owned_province = { is_city = yes OR = { colonial_region = colonial_georgia colonial_region = colonial_southcarolina } } is_year = 1765 NOT = { is_year = 1810 }", 20, once="global")
    ev("ga_revival.8", "The Embers of Revival",
       "The great crowds have gone home. Edwards was dismissed by his own church over who might take communion, and died of a smallpox inoculation. Whitefield, worn out, preached his last sermon from a staircase with a candle in his hand, until it burned down. But people who once chose their own preacher have not forgotten how it felt to choose.",
       "RELIGION", [
        ("What was kindled here will not go out.", "remove_country_modifier = ga_new_light remove_country_modifier = ga_old_light" + mod("ga_revival_cooled", 25) + " add_liberty_desire = 5" + ident(12), 1)],
       ON + " is_year = 1765 NOT = { is_year = 1795 }", 15, once="country")

# ------------------------------------------------------------ Anglicans and Methodists
def anglican(ev, ident, mod, pmod, plant, loc):
    HOME = "religion = anglican capital_scope = { continent = europe }"
    MINE = "OR = { province_id = 239 province_id = 233 province_id = 4372 province_id = 245 province_id = 246 province_id = 244 }"
    ev("ga_anglican.1", "The Holy Club",
       "At Oxford a few students rise at four, fast twice a week, visit prisoners, and account for every hour of the day. Other undergraduates have called them Bible Moths, the Holy Club, and lastly Methodists. Their leader John Wesley went out to Georgia to convert the natives and came home asking who would convert him. Then, at a meeting in Aldersgate Street, he felt his heart strangely warmed.",
       "UNIVERSITY", [
        ("The world is my parish.", "enable_religion = methodist add_church_power = 25" + mod("ga_holy_club", 25) + plant("methodist", MINE), 60),
        ("The pretending to extraordinary revelations is a horrid thing.", "enable_religion = methodist" + mod("ga_closed_pulpits", 15) + plant("methodist", MINE) + plant("methodist", MINE), 40)],
       HOME + " any_owned_province = { region = british_isles_region " + MINE + " } is_year = 1729 NOT = { is_year = 1790 }", 20, once="global")
    ev("ga_anglican.2", "Field Preaching at Kingswood",
       "Shut out of the churches, George Whitefield went to the coal pits at Kingswood, and persuaded a reluctant John Wesley to follow. Miners who had never been inside a church stood in the open and listened, and the tears cut white lines down their black faces. Charles Wesley is writing them hymns, and they sing them on the way to the pit.",
       "STREET_SPEECH", [
        ("They have gone where we would not.", plant("methodist", MINE) * 2 + " random_owned_province = { limit = { region = british_isles_region religion = methodist } add_base_production = 1 add_unrest = -5 }", 60),
        ("Set the magistrates on them.", "random_owned_province = { limit = { " + MINE + " } add_unrest = 6 } add_church_power = 20" + mod("ga_closed_pulpits", 15), 40)],
       HOME + " is_religion_enabled = methodist is_year = 1739 NOT = { is_year = 1800 }", 18, once="country")
    # sent by the Colonial Bishop aspect and by ga_anglican.4
    ev("ga_anglican.3", "A Bishop Lands",
       [("religion = anglican", "For a century and a half our clergy have had to cross the ocean to be ordained, and one in five has died on the way. Now a bishop has come to us. He has brought a chaplain, a coach and a great many trunks. Our own people are pleased. Every dissenter in the colony wants to know when he will ask for tithes, and a court to collect them."),
        ("", "A cartoon is going round the taverns. It shows a crowd on the wharf shoving a bishop's ship back out to sea, throwing copies of Locke at his head, and shouting: No lords, spiritual or temporal, in New England! The real bishop landed this morning.")],
       "ANGRY_MOB", [
        ("Receive him with honour.", mod("ga_colonial_bishop", 20) + " random_owned_province = { limit = { is_city = yes ga_protestant = yes NOT = { religion = anglican } } change_religion = anglican }" + ident(8), 50, "is_colonial_nation = yes"),
        ("Send him home on the next tide.", "add_liberty_desire = 15 add_prestige = 5" + ident(15), 50)])
    ev("ga_anglican.4", "The Bishop Controversy",
       "The Archbishop of Canterbury has long wanted a bishop for the American colonies, and thinks the time has come. Clergy there have begged for one. But the newspapers in Boston and Philadelphia write of nothing else, and John Adams says that fear of it has roused not only the inquiring mind but the common people to question the whole authority of Parliament.",
       "DEBATE_REPUBLICAN", [
        ("Send the bishop.", "add_church_power = 50 " + TO_COLONIES.format("ga_protestant = yes ga_new_world_nation = yes", "country_event = { id = ga_anglican.3 days = 60 }"), 30),
        ("Not while tempers are so high.", "add_church_power = -20 " + TO_COLONIES.format("ga_protestant = yes ga_new_world_nation = yes", mod("ga_bishop_refused", 15)), 60),
        ("Offer the dissenters written guarantees.", "add_dip_power = -50 add_prestige = -5 " + TO_COLONIES.format("ga_protestant = yes ga_new_world_nation = yes", "add_liberty_desire = -10"), 20)],
       "religion = anglican " + COLONY_OF.format("ga_protestant = yes ga_new_world_nation = yes") + " is_year = 1748 NOT = { is_year = 1785 }", 18, once="global")
    ev("ga_anglican.5", "The King's Prayers",
       "Every Anglican priest has sworn at his ordination to pray for the king by name. Now his neighbours are at war with that king. In Maryland the Reverend Jonathan Boucher preaches with a pair of loaded pistols on the cushion. In Philadelphia the vestry has crossed out the king's name in ink. In Virginia Peter Muhlenberg ended his sermon, opened his gown, and stood there in a colonel's uniform.",
       "CIVIL_WAR", [
        ("There is a time to pray and a time to fight.", mod("ga_patriot_clergy", 10) + mod("ga_divided_clergy", 10) + " random_owned_province = { limit = { religion = anglican is_capital = no } ga_gather = { faith = methodist } }" + ident(15), 60),
        ("Strike the king from the prayer book.", mod("ga_divided_clergy", 5) + " add_stability = -1 add_prestige = 5" + ident(12), 30),
        ("Drive out the Tory parsons.", "add_years_of_income = 0.5 add_stability = -1 " + " random_owned_province = { limit = { religion = anglican is_capital = no } ga_gather = { faith = baptist } } " * 2 + ident(15), 25)],
       "ga_new_world_nation = yes ga_free_colony = yes is_at_war = yes OR = { religion = anglican any_owned_province = { religion = anglican } } is_year = 1650", 60, once="country", immediate="hidden_effect = { set_global_flag = ga_anglican_break }")
    ev("ga_anglican.6", "What Becomes of the King's Church?",
       "The war is over, and the Church of England has no England. Half the parsons have fled. Samuel Seabury sailed to be made a bishop, but in London he could not swear loyalty to the king, so the nonjuring bishops of Scotland consecrated him in an upper room in Aberdeen. In the assembly, meanwhile, Jefferson's bill declares that almighty God hath created the mind free.",
       "DIPLOMACY_SIGNING", [
        ("Pass the Statute for Religious Freedom.", mod("ga_disestablished", 50) + " remove_country_modifier = ga_divided_clergy " + plant("baptist", "religion = anglican") + plant("methodist", "religion = anglican") + ident(10), 60),
        ("Form a Protestant Episcopal Church.", mod("ga_episcopal", 40) + " remove_country_modifier = ga_divided_clergy add_stability = 1" + ident(6), 40, "religion = anglican"),
        ("Tax everyone for the church of their choice.", "add_years_of_income = 0.3 add_stability = 1 remove_country_modifier = ga_divided_clergy", 15)],
       "ga_new_world_nation = yes ga_free_colony = yes is_subject = no is_at_war = no has_country_flag = ga_f_ga_anglican_5", 40, once="country")
    ev("ga_anglican.7", "The Lost American Flock",
       "Refugee clergy crowd the antechambers of Lambeth Palace, with stories of burned glebes and gutted churches. The Church has never before lost a nation. Some bishops blame the dissenters. Others ask, more quietly, why in all those years nobody ever sent the Americans a bishop.",
       "CHURCH_ESTATE_UPSET", [
        ("Found new sees for the loyal colonies.", "add_church_power = 40 add_dip_power = -50 " + TO_COLONIES.format("ga_protestant = yes", "add_liberty_desire = -10"), 60),
        ("It was the dissenters' doing.", mod("ga_lost_flock", 15) + " add_absolutism = 5", 40)],
       HOME + " has_global_flag = ga_anglican_break is_year = 1650 ga_british = yes", 30, once="global")
    ev("ga_anglican.8", "The Christmas Conference",
       "John Wesley never meant to leave the Church. But there are thousands of Methodists in America with nobody to baptise their children, so he has laid hands on Thomas Coke and sent him over. Coke found Francis Asbury, who had ridden more miles than any man in the country, and at Christmas in Baltimore sixty preachers voted themselves into a church. Asbury was back in the saddle by morning.",
       "SHIP_SAILING", [
        ("Offer them Christ.", "enable_religion = methodist " + plant("methodist", "") * 3 + ident(10), 80),
        ("Another sect. As if we were short of them.", "enable_religion = methodist " + plant("methodist", "") + " add_stability = 1", 20)],
       "ga_new_world_nation = yes ga_protestant = yes ga_north_america = yes OR = { is_religion_enabled = methodist is_year = 1780 } is_year = 1766 NOT = { is_year = 1815 }", 18, once="country")

# ------------------------------------------------------------ the Society of Jesus
def jesuit(ev, ident, mod, pmod, plant, loc):
    PAR = "OR = { colonial_region = colonial_paraguay province_id = 2855 }"
    LAT = "ga_new_world_nation = yes religion = catholic"
    ev("ga_jesuit.1", "The Reductions of Paraguay",
       "Far up the Paraná, Jesuit fathers have gathered the Guaraní into towns laid out around a square, where no slaver may set foot. They print books in Guaraní, cast bells, and build violins good enough for cathedrals. Slave raiders from São Paulo want the people. Our own landowners want their labour. The fathers want muskets for the militia.",
       "COLONIZATION", [
        ("Arm the missions.", "random_owned_province = { limit = { " + PAR + " is_city = yes }" + pmod("ga_mission_town", 120) + " add_base_production = 1 add_base_manpower = 1 change_religion = catholic }" + mod("ga_reductions", 60) + ident(4), 75),
        ("The landowners need hands.", mod("ga_encomenderos", 40) + " random_owned_province = { limit = { " + PAR + " } add_unrest = 6 add_base_tax = 1 }", 25)],
       LAT + " any_owned_province = { " + PAR + " is_city = yes } is_year = 1607 NOT = { is_year = 1740 }", 18, once="global")
    ev("ga_jesuit.2", "Our Lady, Patroness of New Spain",
       "When the great plague came, Mexico City begged the Virgin of Guadalupe for relief, and swore to take her as its patron. She appeared on Tepeyac to a man of this land, spoke Nahuatl, and left her image on his cloak with a dark face. A Jesuit has found the verse for it: non fecit taliter omni nationi. She has not done the like for any other nation.",
       "PRAYING", [
        ("She is ours, and we are hers.", mod("ga_guadalupe", 50) + " add_liberty_desire = 5" + ident(15), 85),
        ("Our Lady of the Remedies was good enough for Cortés.", "add_stability = 1 add_liberty_desire = -5", 15)],
       LAT + " owns = 852 is_year = 1737", 20, once="global")
    ev("ga_jesuit.3", "A Rose in Lima",
       "Isabel Flores de Oliva wore a crown of thorns under her roses, and nursed the sick of Lima in her mother's house. Rome has now made her a saint, the first ever born in the Americas. Some in the curia are said to have doubted it. A saint, from Lima? The city has been ringing its bells for a week.",
       "FEAST", [
        ("Heaven speaks with our accent.", mod("ga_santa_rosa", 40) + " add_papal_influence = 10" + ident(10), 1)],
       LAT + " owns = 809 is_year = 1671 NOT = { is_year = 1800 }", 20, once="global")
    EXPEL = " add_years_of_income = 0.5 add_papal_influence = -25 remove_country_modifier = the_societas_jesu set_country_flag = ga_expelled_jesuits set_global_flag = ga_jesuits_expelled" + mod("ga_regalism", 25) + \
        "PAP = { add_opinion = { who = ROOT modifier = ga_opinion_expelled_jesuits } } " + TO_COLONIES.format("religion = catholic ga_new_world_nation = yes", "country_event = { id = ga_jesuit.5 days = 90 }")
    ev("ga_jesuit.4", "The Expulsion of the Jesuits",
       [("culture_group = iberian OR = { primary_culture = portugese primary_culture = brazilian }", "The Marquis of Pombal has had enough of the Jesuits. They armed the Guaraní against a treaty between two crowns. They had, he insists, a hand in the shots fired at the king. And they sit on land, cattle and schools from Pará to the Plate that answer to nobody in Lisbon. He has the decree ready. It needs only a signature."),
        ("culture_group = iberian", "Sealed orders have gone to every governor in the empire, to be opened on one night, on pain of death. The royal ministers blame the Society of Jesus for the riots in the capital, for the war in the missions, and for owing obedience to Rome before the crown. As for our reasons, His Majesty is to say only this: I keep them locked in my royal breast."),
        ("culture_group = french", "Father Lavalette's sugar ventures in Martinique went bankrupt, and the Society declined to pay. His creditors sued, and so for the first time the Paris Parlement got to read the Jesuits' constitutions. It did not like them. The magistrates want the colleges closed and the order dissolved in all our dominions."),
        ("", "The Society of Jesus teaches our children, hears the confessions of our ministers, and runs its missions overseas like a state of its own. Reforming ministers across Catholic Europe have decided that no crown can share its house with it. They urge us to act as well, and quickly, and at night.")],
       "COURT", [
        ("Expel them from every one of our dominions.", EXPEL, 75),
        ("Place their colleges under royal inspection.", "add_adm_power = -100 set_country_flag = ga_expelled_jesuits " + TO_COLONIES.format("religion = catholic", "add_liberty_desire = 3"), 15),
        ("We will protect the Society.", "add_papal_influence = 30 add_absolutism = -10 set_country_flag = ga_expelled_jesuits" + mod("ga_jesuit_haven", 30) + "PAP = { add_opinion = { who = ROOT modifier = ga_opinion_sheltered_jesuits } }", 10)],
       "religion = catholic NOT = { tag = PAP } is_subject = no NOT = { has_country_flag = ga_expelled_jesuits } " + COLONY_OF.format("religion = catholic ga_new_world_nation = yes") + " is_year = 1757", 14, once="country", major=True)
    ev("ga_jesuit.5", "The Night of the Expulsion",
       [("owns = 852", "Before dawn soldiers knocked at every Jesuit college in New Spain at once. By sunrise the best teachers in the country were on the road to Veracruz. In San Luis Potosí and Guanajuato miners rose up to stop the carts. The viceroy hanged dozens, and put out a proclamation: the subjects of the great monarch were born to be silent and obey, and not to discuss the high affairs of government. They are discussing it everywhere."),
        ("any_owned_province = { " + PAR + " }", "The fathers left the missions quietly and told the Guaraní not to resist. The caciques of San Luis wrote to the governor, in Guaraní: we are not slaves, and we do not like the way of the Spaniards, where each looks only after himself. Already the new administrators are selling off the cattle."),
        ("primary_culture = portugese", "They were put aboard ship without their books. For two centuries the Jesuits taught in Bahia, in Rio and in São Paulo, a town that grew up around their schoolhouse. Now the classrooms are shut and the villages of the interior have been handed to directors who count the people in them as labour."),
        ("culture_group = french", "The bells of the Jesuit missions are silent from the Saint Lawrence to the Illinois. Chapels have been auctioned and pulled down, vestments and all. The habitants, who had no quarrel with the fathers, wonder what else might be sold over their heads in Paris."),
        ("", "Soldiers came for the Jesuits before first light, with orders that nobody was to speak to them. Nearly all the fathers they marched to the harbour were born here. They were our brothers, uncles and teachers. The colony has learned in one night how little anyone across the ocean needs to ask us.")],
       "LAND_MILITARY", [
        ("Born to be silent and obey.", mod("ga_empty_colleges", 25) + " add_liberty_desire = 10 set_country_flag = ga_jesuits_gone every_owned_province = { limit = { has_province_modifier = jesuit_mission } remove_province_modifier = jesuit_mission } every_owned_province = { limit = { has_province_modifier = ga_mission_town } remove_province_modifier = ga_mission_town" + pmod("ga_mission_ruins", 30) + " } remove_country_modifier = ga_reductions" + ident(25), 70),
        ("Stop the carts!", mod("ga_empty_colleges", 15) + " add_liberty_desire = 20 set_country_flag = ga_jesuits_gone random_owned_province = { limit = { is_city = yes is_capital = no } spawn_rebels = { type = anti_tax_rebels size = 1 } add_unrest = 5 } every_owned_province = { limit = { has_province_modifier = jesuit_mission } remove_province_modifier = jesuit_mission }" + ident(35), 30)],
       "NOT = { has_country_flag = ga_jesuits_gone }")
    ev("ga_jesuit.6", "Letters from the Exiles",
       [("owns = 852", "In a cold room in Bologna, Francisco Javier Clavijero is writing the history of Mexico from memory. European philosophers claim that everything in the New World is smaller, weaker and more stupid. He answers them page by page, with the laws of the Mexica, the poetry of Nahuatl, and the height of the maize. He signs himself a Mexican."),
        ("any_owned_province = { colonial_region = colonial_chile }", "Juan Ignacio Molina had to leave his notes behind when they expelled him. In Bologna he has rewritten them: every bird, tree, volcano and river of Chile, and the long unconquered wars of the Mapuche. Readers across Europe now know the country better than its own governors do."),
        ("any_owned_province = { colonial_region = colonial_peru }", "Juan Pablo Viscardo was a boy from Arequipa when they expelled him. He has spent his exile writing one letter, to the Spanish Americans. The New World is our country, it begins, and its history is ours. It ends by saying that the moment has come to be a different people from our oppressors. Copies are being passed from hand to hand."),
        ("", "They took the fathers' books away, but they could not take their memories. From garrets in Italy, exiled Jesuits are writing about the rivers, saints, plants and peoples of the land they were born in. Their books come back to us hidden in bales of cloth, and we read about our own country for the first time as if it were one.")],
       "BIG_BOOK", [
        ("This is who we are.", mod("ga_creole_letters", 30) + " add_liberty_desire = 5" + ident(25), 80),
        ("Burn whatever the customs house finds.", "add_stability = 1 add_liberty_desire = 5" + ident(10), 20)],
       LAT + " has_country_flag = ga_jesuits_gone", 14, once="country")
    ev("ga_jesuit.7", "Dominus ac Redemptor",
       "The ambassadors of the Catholic crowns come every week, and they do not come to pray. They want the Society of Jesus abolished everywhere and for ever, and hint at schism if they are refused. The general of the order would change nothing: let them be as they are, or not be. The brief is on the table. The pope is said to have wept over it.",
       "POPE_PREACHING", [
        ("Suppress the Society.", "add_prestige = -20 add_reform_desire = -0.02 set_global_flag = ga_jesuits_suppressed every_country = { limit = { religion = catholic has_country_flag = ga_expelled_jesuits } add_opinion = { who = ROOT modifier = ga_opinion_sheltered_jesuits } }", 80),
        ("Rome does not abandon her own.", "add_prestige = 15 add_stability = -1" + mod("ga_jesuit_haven", 30), 20)],
       "tag = PAP has_global_flag = ga_jesuits_expelled is_year = 1765", 14, once="global", major=True)
    ev("ga_jesuit.8", "Shelter in the East",
       "The pope has abolished the Jesuits, but a papal brief has no force until the ruler publishes it. Two sovereigns who care nothing for Rome have noticed that their best schools are run by priests nobody else wants. If we simply forget to publish it, then for us the Society of Jesus still exists.",
       "UNIVERSITY", [
        ("What brief? We have received no brief.", mod("ga_jesuit_haven", 40) + " change_innovativeness = 3", 70), ("We have scholars of our own.", "add_prestige = 5", 30)],
       "has_global_flag = ga_jesuits_suppressed NOT = { religion = catholic } religion_group = christian capital_scope = { continent = europe } is_subject = no any_owned_province = { religion = catholic } total_development = 200", 15, once="country")

# ------------------------------------------------------------ Second Great Awakening
def second(ev, ident, mod, pmod, plant, loc):
    NA = "ga_new_world_nation = yes ga_protestant = yes ga_north_america = yes"
    ON = NA + " has_global_flag = ga_second_awakening"
    ev("ga_second.1", "Cane Ridge",
       "They came to Cane Ridge in Bourbon County for a communion weekend, in wagons, and kept coming, until there were perhaps twenty thousand of them in a state where the biggest town had two. Presbyterians, Baptists and Methodists preached at the same time from stumps and wagon beds. People fell by the hundred as if shot. The noise, one man wrote, was like the roar of Niagara. A second Great Awakening has begun.",
       "STREET_SPEECH", [
        ("Lord, send the fire!", "set_global_flag = ga_second_awakening" + mod("ga_camp_meetings", 25) + plant("baptist", "ga_frontier = yes") + plant("methodist", "ga_frontier = yes") + plant("methodist", "") + ident(15), 80),
        ("More souls were begot than saved.", "set_global_flag = ga_second_awakening add_stability = 1 " + plant("methodist", "") + ident(6), 20)],
       NA + " is_year = 1795 num_of_cities = 2", 18, once="global", major=True)
    ev("ga_second.2", "Circuit Riders",
       "He is twenty-three years old, owns a horse, a Bible, a hymn book and a coat, and has four hundred miles to ride before he sees the same cabin again. Half of his kind die before thirty. Settlers in the back country joke that a man unloading his wagon in the wilderness will find a Methodist preacher already waiting to ask about his soul.",
       "PEASANTS_BARTERING", [
        ("Give the man a fresh horse.", plant("methodist", "") * 2 + mod("ga_camp_meetings", 15) + ident(8), 70),
        ("Our Baptist farmers need no riders.", plant("baptist", "") * 2 + ident(8), 40)],
       ON, 14, once="country")
    ev("ga_second.3", "The Benevolent Empire",
       "If a soul can choose to be saved, then so can a nation. The converted are founding societies for everything: to print Bibles, to teach Sunday school, to close the grog shops, to visit the insane. Women who may not vote or speak in church are running most of them, keeping the accounts and learning how to organise.",
       "BURGHER_ESTATE", [
        ("Let us make the world over again.", mod("ga_benevolent_empire", 30) + " add_treasury = -50" + ident(8), 75),
        ("Keep the pulpit out of the tavern.", "add_years_of_income = 0.2", 25)],
       ON + " is_year = 1800", 14, once="country")
    ev("ga_second.4", "Conscience and the Slaveholder",
       "In Philadelphia Richard Allen was pulled from his knees for praying in the white section, and walked out to found a church of his own. It has become a denomination. Methodist conferences once told their members to free their slaves, and then lost their nerve. A new generation of the converted reads the same Bible, and asks how the matter can possibly wait.",
       "STREET_SPEECH", [
        ("Slavery is a sin. Say so.", mod("ga_abolition_societies", 40) + " add_stability = -1 add_prestige = 10 random_owned_province = { limit = { is_city = yes development = 10 }" + pmod("ga_black_church", 50) + " }" + ident(8), 45),
        ("The church must not meddle in politics.", "add_stability = 1 random_owned_province = { limit = { is_city = yes development = 10 } add_unrest = 5 }", 55)],
       ON + " is_year = 1800", 10, once="country")
    BURN = "OR = { province_id = 958 province_id = 959 province_id = 960 province_id = 961 }"
    ev("ga_second.5", "The Burned-over District",
       "One revival after another has swept western New York, until preachers complain that there is no fuel left to burn. Every village has a prophet. There are Shakers who dance and do not marry, followers of a woman who says she died and returned as the Publick Universal Friend, and a tall young lawyer named Finney who prays for sinners by name and to their faces.",
       "RELIGIOUS_TURMOIL", [
        ("Let a hundred churches bloom.", "every_owned_province = { limit = { " + BURN + " is_city = yes }" + pmod("ga_burned_over", 40) + " }" + plant("baptist", BURN) + plant("methodist", BURN) + ident(8), 1)],
       ON + " any_owned_province = { " + BURN + " is_city = yes }", 25, once="global")
    ev("ga_second.6", "A Boy in the Woods",
       "Joseph Smith, a farmer's son of fourteen from Palmyra, went into the woods to ask God which of all the quarrelling churches was the right one. None of them, came the answer. So he tells it. He says too that an angel has shown him golden plates, buried in a nearby hill, that tell of ancient peoples of this continent. His family believes him. So, already, do some of the neighbours.",
       "COMET_SIGHTED", [
        ("In this country anyone may have a revelation.", "random_owned_province = { limit = { " + BURN + " is_city = yes } ga_gather = { faith = mormon } add_base_tax = 1 }" + ident(10), 65),
        ("Run the family out of the county.", "random_owned_province = { limit = { ga_frontier = yes is_city = yes is_capital = no } ga_gather = { faith = mormon } } random_owned_province = { limit = { " + BURN + " } add_unrest = 5 }" + ident(5), 35)],
       ON + " any_owned_province = { has_province_modifier = ga_burned_over } is_year = 1806", 14, once="global")
    ev("ga_second.7", "The Saints Go West",
       "They have been tarred in one county and burned out of the next, and their neighbours fear a people who vote, trade and drill as one. Now the leaders of the Latter Day Saints have read a trapper's account of a valley beside a salt lake, beyond the mountains, which nobody else wants. That, they say, is exactly what recommends it. The handcarts are being loaded.",
       "EXPLORERS", [
        ("This is the place.", "if = { limit = { 1922 = { is_empty = yes } } 1922 = { create_colony = 400 change_religion = mormon } } else = { random_owned_province = { limit = { is_city = yes is_capital = no NOT = { development = 10 } NOT = { religion = mormon } } ga_gather = { faith = mormon } add_base_tax = 1 add_base_production = 1 } } add_country_modifier = { name = ga_camp_meetings duration = 3650 }", 60),
        ("Guarantee them safety where they are.", "add_stability = 1 random_owned_province = { limit = { religion = mormon } add_base_production = 2 add_base_manpower = 1 add_unrest = 4 }", 40)],
       "ga_new_world_nation = yes any_owned_province = { religion = mormon } is_religion_enabled = mormon NOT = { religion = mormon }", 20, once="global")

# ------------------------------------------------------------ becoming a people
def identity(ev, ident, mod, pmod, plant, loc):
    DONE = " hidden_effect = { set_country_flag = ga_awakened ga_release_culture = yes ga_clear_identity_tiers = yes } "
    ev("ga_identity.1", "A New People",
       [("religion = catholic culture_group = iberian", "They call us criollos, as if to be born here were a kind of illness. We may not be viceroys or archbishops. They took our teachers in the night and told us to keep silent. But we have our own saints now, our own Virgin and our own historians, and the names of our own rivers in our mouths. In [Root.Capital.GetName] nobody says any more that they are from Spain or Portugal, where they have never been."),
        ("religion = catholic", "Our parish registers go back five generations, and nobody in the old country remembers our names. The kingdom that sent us has closed our schools and traded our borders at tables where we had no chair. We have kept the faith, the songs and the language. But we have kept them here, and they have changed with us."),
        ("ga_protestant = yes ga_british = yes", "What was it? Not the taxes, at least not at first. Perhaps it was standing in a field with ten thousand strangers from five colonies, all weeping at the same sentence. People who chose their own preacher went on to choose their own college, their own committee, their own captain. Sometime between the revival and today, the people of [Root.GetName] stopped saying home when they meant Britain."),
        ("", "Our grandparents crossed the sea carrying one country and settled in another. We pray in churches they never saw, quarrel in words they would not know, and bury our dead in this ground. The people of [Root.GetName] have looked up from their work and found that they are a people.")],
       "CULTURE", [
        ("We have a name of our own now.",
         "custom_tooltip = ga_awaken_tt hidden_effect = { dc_set_new_world_primary_culture = yes capital_scope = { area = { limit = { owned_by = ROOT is_city = yes dc_wrong_new_world_culture = yes } dc_set_new_world_culture = yes } } "
         "if = { limit = { any_owned_province = { is_city = yes dc_wrong_new_world_culture = yes OR = { has_province_modifier = ga_revival has_province_modifier = ga_mission_ruins has_province_modifier = ga_burned_over } } } every_owned_province = { limit = { is_city = yes dc_wrong_new_world_culture = yes OR = { has_province_modifier = ga_revival has_province_modifier = ga_mission_ruins has_province_modifier = ga_burned_over } } dc_set_new_world_culture = yes } } }" +
         DONE + " set_country_flag = embraced_new_colonial_culture" + mod("ga_awakened_nation", 20) + " add_prestige = 15 "
         "if = { limit = { is_colonial_nation = yes } add_liberty_desire = 10 colonial_parent = { country_event = { id = ga_identity.2 days = 30 } } }", 1),
        ("We are still sons and daughters of the old country.", "hidden_effect = { set_country_flag = ga_refused ga_clear_identity_tiers = yes clr_country_flag = ga_holding_culture set_country_flag = rejected_new_colonial_culture } add_liberty_desire = -20" + mod("ga_loyal_colony", 40), 0, "is_colonial_nation = yes ai = no")],
       "NOT = { has_country_flag = ga_awakened } NOT = { has_country_flag = ga_refused }")
    loc("ga_awaken_tt", "Our capital area, and every land touched by revival, takes up the culture of the New World. The rest will follow in time.")
    ev("ga_identity.2", "They No Longer Call It Home",
       "The governor's letters from [From.GetName] used to complain about the weather. The latest is about a word. The people there have begun to use a new name for themselves, he writes, and they do not seem to notice that they are doing it. He recommends either great generosity or a great many soldiers, and does not think there will be time for both.",
       "DIPLOMACY", [
        ("Be generous.", "add_dip_power = -50 add_mercantilism = -2 FROM = { add_liberty_desire = -15 }", 45),
        ("They are subjects, whatever they call themselves.", "add_mercantilism = 2 add_absolutism = 3 FROM = { add_liberty_desire = 10 }", 45),
        ("Let time sort it out.", "add_prestige = -5", 20)])
