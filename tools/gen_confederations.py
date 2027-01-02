#!/usr/bin/env python3
"""Confederations: a congress of a province group's states, a constitutional
convention, ratification, and then a union or a break-up.

Generic for every province group (American, Gran Colombian, ...) and every
culture: the founder becomes its family's nation of the group. The text and
the AI's choices change with the region and the founder's culture.

It reuses gen_formables.py (parsing, families, paths) without running it, and
writes only its own dc_ files, listed in generated_confederations.txt.

  gen_confederations.py              write the mod files
  gen_confederations.py --test DIR   also write DIR/conf_test.txt, a console
                                     script (`run conf_test.txt`) for a test

Tag literals (change_tag, exists, tag = XYZ) stay in common/scripted_*: the
tag picker in gen_formables.py reads decisions/ and events/ for tags in use,
and would move the group nations' tags if it found them there.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "gen_formables.py"), encoding="utf-8").read().rsplit("\nmain()", 1)[0]
_argv, sys.argv = sys.argv, ["gen_formables.py"]
F = {"__name__": "gen_formables", "__file__": os.path.join(HERE, "gen_formables.py")}
exec(_src, F)
sys.argv = _argv

MOD, FAMILIES, read = F["MOD"], F["FAMILIES"], F["read"]
GROUP_ORDER, GROUP_ADJECTIVES, GROUP_OWN = F["GROUP_ORDER"], F["GROUP_ADJECTIVES"], F["GROUP_OWN"]
# Confederations of our own that are not province groups: a capital in any of
# these colonial regions. Tags: the nation it becomes, per culture family.
EXTRA_GROUPS = {
    "southern": dict(adj="Southern", own={"en": "DIX"},
                     regions=["maryland", "virginia", "northcarolina", "southcarolina", "georgia", "florida", "louisiana", "texas"]),
    "plata": dict(adj="Platine", own={"es": "LAP"}, regions=["la_plata", "uruguay", "paraguay"]),
}
GROUPS = list(GROUP_ORDER) + list(EXTRA_GROUPS)
# The congress is a nation of its own, seated in the group's great city: the
# first of these provinces that the founder or a joining state owns.
SEATS = {
    "american_territory": [956, 952],          # Philadelphia, Richmond
    "canadian_territory": [989, 993],          # Kingston, Montreal
    "gran_colombian_territory": [825, 831],    # Bogota, Caracas
    "peruvian_territory": [809],               # Lima
    "venezuelan_guyana": [831, 743],           # Caracas, Essequibo
    "brazilian_guyana": [744, 746],            # Demerara, Cayenne
    "brazilian_territory": [763],              # Rio de Janeiro
    "central_american_territory": [841],       # Guatemala
    "australia_territory": [1087, 1090],       # Melbourne, Sydney
    "caribbean_territory": [502, 484],         # Port of Spain, Havana
    "mexican_territory": [852],                # Mexico
    "southern": [924, 952],                    # Montgomery, Richmond
    "plata": [778, 2836],                      # Buenos Aires, Tucuman
}
# what the congress is called until its convention gives it the union's name
CONGRESS_NAMES = {
    "american_territory": ("Continental Congress", "Continental"),
    "gran_colombian_territory": ("Congress of Angostura", "Angosturan"),
    "mexican_territory": ("Congress of Anahuac", "Anahuac"),
    "plata": ("Congress of Tucuman", "Platine"),
    "australia_territory": ("Federal Council of Australasia", "Australasian"),
    "caribbean_territory": ("West Indian Congress", "West Indian"),
    "southern": ("Provisional Confederate Congress", "Confederate"),
    "brazilian_territory": ("Constituent Assembly of Brazil", "Brazilian"),
}
ADJS = list(GROUP_ADJECTIVES) + [v["adj"] for v in EXTRA_GROUPS.values()]

def in_group(g):
    """trigger (province scope): the province lies in confederation g's lands"""
    if g in EXTRA_GROUPS:
        return "OR = { " + " ".join(f"colonial_region = colonial_{r}" for r in EXTRA_GROUPS[g]["regions"]) + " }"
    return f"province_group = {g}"
LANGS = ("english", "french", "german", "spanish")
OUTPUT_LIST = os.path.join(HERE, f"generated_confederations{F['_ALL']}.txt")
NS = "dc_conf"
# The subject type of a confederated state. Set it to "vassal" if the game
# does not take a subject type of our own.
SUBJECT = "dc_confederated_state"

# ---------------------------------------------------------------- data

# culture families with a political temper of their own
LEANS = {
    "british": ["en", "sc", "ie", "wl"],
    "iberian": ["es", "ct", "bq", "pt"],
    "spanish": ["es", "ct", "bq"],
    "autocratic": ["nl", "de", "se", "dk", "no", "fi", "ru", "zh", "ja", "ko"],
    "french": ["fr"],
}

# where history happened, and who made it: region -> (families, text)
HIST = {
    "american_territory": ["en"],
    "canadian_territory": ["en", "sc"],
    "australia_territory": ["en", "sc", "ie"],
    "caribbean_territory": ["en"],
    "gran_colombian_territory": ["es"],
    "peruvian_territory": ["es"],
    "central_american_territory": ["es"],
    "mexican_territory": ["es"],
    "brazilian_territory": ["pt"],
    "southern": ["en"],
    "plata": ["es"],
}

# historical rulers: (region, executive) -> define_ruler fields
RULERS = {
    ("american_territory", "presidential"): ('"George"', '"Washington"', 4, 5, 5),
    ("gran_colombian_territory", "presidential"): ('"Simón"', '"Bolívar"', 4, 5, 6),
    ("gran_colombian_territory", "autocrat"): ('"Simón"', '"Bolívar"', 4, 5, 6),
    ("mexican_territory", "monarchy"): ('"Agustín"', '"de Iturbide"', 2, 3, 5),
    ("mexican_territory", "presidential"): ('"Guadalupe"', '"Victoria"', 3, 3, 4),
    ("mexican_territory", "autocrat"): ('"Antonio"', '"López de Santa Anna"', 2, 4, 4),
    ("brazilian_territory", "monarchy"): ('"Pedro"', '"de Bragança"', 3, 4, 4),
    ("central_american_territory", "presidential"): ('"Francisco"', '"Morazán"', 4, 4, 5),
    ("peruvian_territory", "autocrat"): ('"Andrés"', '"de Santa Cruz"', 5, 4, 4),
    ("peruvian_territory", "presidential"): ('"Andrés"', '"de Santa Cruz"', 5, 4, 4),
    ("canadian_territory", "parliamentary"): ('"John A."', '"Macdonald"', 5, 5, 2),
    ("australia_territory", "parliamentary"): ('"Edmund"', '"Barton"', 4, 4, 1),
    ("caribbean_territory", "parliamentary"): ('"Grantley"', '"Adams"', 4, 3, 1),
    ("southern", "presidential"): ('"Jefferson"', '"Davis"', 3, 3, 4),
    ("plata", "autocrat"): ('"Juan Manuel"', '"de Rosas"', 4, 3, 5),
    ("plata", "presidential"): ('"Bernardino"', '"Rivadavia"', 5, 3, 2),
}

EXECUTIVES = ["monarchy", "presidential", "parliamentary", "autocrat"]
STRUCTURES = ["confederal", "federal", "unitary"]
# centralisation each choice adds: <= 1 too loose, 2-4 balanced, >= 5 too much
WEIGHT = {"monarchy": 2, "presidential": 1, "parliamentary": 0, "autocrat": 4,
          "confederal": 0, "federal": 2, "unitary": 4,
          "states": -1, "compromise": 0, "national": 1}

# ---------------------------------------------------------------- text

# per region: congress, articles, convention, structure, compromise, union,
# failure, dissolution, crisis
R = {
"american_territory": dict(
    congress="Delegates of the American states gather at Philadelphia as a Continental Congress. They are thirteen quarrelling republics that agree on little except that no distant crown will rule them. A committee is drafting Articles of Confederation: a firm league of friendship, in which each state keeps its sovereignty, freedom and independence.",
    articles="The Articles of Confederation are ratified. Congress can make war and peace, but it cannot tax, it cannot regulate trade and it cannot make a single state obey. Its requisitions go unanswered and its paper money is worthless.",
    convention="Fifty-five delegates meet behind closed shutters in the Pennsylvania State House. Madison has brought the Virginia Plan, a national government resting on the people rather than the states; Hamilton would go further still, while the small states fear being swallowed. Washington presides. First: who will execute the laws?",
    structure="Madison's plan would let Congress veto state laws; Paterson's New Jersey Plan would only patch the Articles. Between them lies a federal republic: a national government supreme in its sphere, the states sovereign in theirs.",
    compromise="Large states want seats by population, small states one vote each. Sherman and Ellsworth of Connecticut propose the Great Compromise: a House for the people and a Senate for the states.",
    union="The Constitution is ratified. Hamilton, Madison and Jay have argued its case in the Federalist Papers, the Anti-Federalists have won a Bill of Rights, and a more perfect union takes the place of the old league.",
    failure="The ratifying conventions reject the Constitution. The Anti-Federalists warn of a consolidated tyranny and the states keep their old league, weaker than ever.",
    dissolution="Congress can no longer even raise a quorum. Shays's rebels march, the states raise tariffs against each other, and the confederation falls apart into regional leagues.",
    crisis="A state convention declares the federal law null and void within its borders and threatens to leave the union if it is enforced."),
"canadian_territory": dict(
    congress="Delegates of the northern provinces meet at Charlottetown. The Maritimes came to discuss a union of their own, but the larger provinces have arrived with a grander scheme.",
    articles="A loose association of the provinces is agreed. Each keeps its legislature, its tariffs and its debts, and the common council meets only to talk.",
    convention="At Quebec the delegates draft the Seventy-Two Resolutions. Macdonald, who wants a single legislature, must reckon with Cartier, who will not hand Lower Canada's language and laws to a Protestant majority.",
    structure="Macdonald would have a legislative union; Quebec and the Maritimes will only accept a federation. The compromise is a strong central parliament with the provinces kept for local matters.",
    compromise="Representation by population for the Commons, equal regions in the Senate, and guarantees for the French language and the separate schools.",
    union="The provinces ratify the British North America scheme. A new dominion runs from sea to sea, and Macdonald forms its first ministry.",
    failure="Nova Scotia's anti-confederates and Quebec's Rouges defeat the scheme, and the provinces go their own ways again.",
    dissolution="The provincial association is dissolved: tariffs go up between the provinces and each makes its own terms with its neighbours.",
    crisis="A province votes to repeal its membership of the union and sends delegates to demand its release."),
"australia_territory": dict(
    congress="The premiers of the Australasian colonies meet as a Federal Council. It has no executive and no revenue, and the largest colony refuses to sit in it at all.",
    articles="The Federal Council sits and passes resolutions that the colonies are free to ignore. Border customs posts still stand on the Murray.",
    convention="A National Australasian Convention meets. Parkes, Barton and Deakin argue for one Commonwealth, and the small colonies for protection against the large.",
    structure="The delegates draw on the American constitution and on Westminster alike: a federal commonwealth with a responsible ministry and a strong Senate.",
    compromise="Free trade or protection? The convention settles on free trade between the colonies, a common tariff against the world, and the Braddon clause to share the customs revenue.",
    union="The people of the colonies vote for federation at referendums, and the Commonwealth is proclaimed. Barton forms the first federal ministry.",
    failure="A colony's referendum falls short of its threshold, and federation is put off for another decade.",
    dissolution="The Federal Council is wound up. Each colony keeps its own customs and its own gauge of railway.",
    crisis="A state votes at a referendum to secede from the Commonwealth and petitions for its release."),
"caribbean_territory": dict(
    congress="Delegates of the island colonies meet at Montego Bay to discuss a federation of the West Indies.",
    articles="A loose federation is agreed. Its government sits in Port of Spain with little revenue and no power over the islands' own taxes or their movement of people.",
    convention="A federal convention meets at Port of Spain. The large islands want their weight; the small islands want help; nobody wants to pay for the others.",
    structure="Should the federation tax, set a customs union and allow free movement, or remain a loose association of self-governing islands?",
    compromise="Seats by population would hand power to the largest island; equal seats would let the small islands outvote it.",
    union="The islands ratify the federal constitution and the federation becomes a single state.",
    failure="The largest island votes at a referendum to leave rather than ratify, and the federal scheme fails.",
    dissolution="The federation is dissolved. As one islander put it, one from ten leaves nought.",
    crisis="An island holds a referendum on leaving the federation."),
"gran_colombian_territory": dict(
    congress="At Angostura, on the Orinoco, Bolívar opens a congress of the liberated provinces. He asks for a single republic of New Granada, Venezuela and Quito, with a hereditary senate and a strong executive, the only power that can hold such a land together.",
    articles="The Fundamental Law unites the provinces in principle. In practice Venezuela, Cundinamarca and Quito each govern themselves, and their caudillos answer to nobody.",
    convention="The Congress of Cúcuta meets to write a constitution. Bolívar wants a strong presidency; Santander, the man of laws, wants the laws to rule. Who will execute them?",
    structure="Bolívar and the Cúcuta centralists want one republic divided into departments, governed from Bogotá. Venezuelans and Quiteños, a long way from Bogotá, want a federation.",
    compromise="Bogotá wants national revenues and a national army; the provinces want their own militias and their own customs.",
    union="The constitution is promulgated. Bolívar is president, Santander governs as vice-president, and Gran Colombia stands as one republic.",
    failure="The provinces refuse the constitution. In Venezuela Páez declares that Bogotá's laws do not run there.",
    dissolution="The union falls apart. Venezuela, New Granada and Quito each go their own way.",
    crisis="Páez and the Venezuelan notables rise in La Cosiata, refusing the orders of Bogotá, and another province threatens to follow."),
"peruvian_territory": dict(
    congress="The Andean provinces of North Peru, South Peru and Bolivia meet in assemblies at Huaura and Sicuani to discuss a confederation.",
    articles="A loose league joins the Andean republics. Each has its own president, army and congress.",
    convention="At Tacna the delegates write the pact of a confederation, with Santa Cruz as its Supreme Protector. How strong should he be?",
    structure="The pact of Tacna would give the Protector command of the armies and foreign affairs; the Lima notables fear rule from La Paz.",
    compromise="Lima's merchants and the southern provinces disagree on tariffs, ports and the capital.",
    union="The pact is ratified and the confederation is proclaimed. Santa Cruz rules as Supreme Protector.",
    failure="Lima and the northern provinces reject the pact of Tacna, calling it a Bolivian conquest.",
    dissolution="The confederation dissolves, and the Andean republics turn on one another.",
    crisis="Exiles and rival generals gather an army and call on the provinces to restore their independence."),
"central_american_territory": dict(
    congress="A National Constituent Assembly of the Central American provinces meets in Guatemala City.",
    articles="The United Provinces of Central America are proclaimed. Each state keeps its own government, and the federation has neither money nor a capital of its own.",
    convention="A convention meets to strengthen the federation. Morazán and the liberals want a working federal government; the Guatemalan conservatives want the old order.",
    structure="Liberals and the smaller states want a federal republic; Guatemala, the largest state, would rule all from one capital.",
    compromise="The church, the tithe and the revenues of the states divide liberals and conservatives.",
    union="The new constitution is ratified, and Morazán governs as president of the Federal Republic.",
    failure="The states reject the constitution, and the federation drifts toward civil war.",
    dissolution="The federation breaks up into five republics.",
    crisis="Carrera's peasant armies rise against the federal government, and a state declares itself sovereign and independent."),
"mexican_territory": dict(
    congress="By the Plan of Iguala the Army of the Three Guarantees has made Mexico independent. A provisional junta gathers delegates of the provinces.",
    articles="A provisional government rules, but the provincial deputations act as their own masters.",
    convention="A constituent congress meets. Iturbide's partisans want an empire; the liberals want a republic.",
    structure="The provinces demand the federation of the 1824 constitution; the centralists want the Siete Leyes, with departments in place of free states.",
    compromise="The fueros of the church and the army, and who pays for them, divide the congress.",
    union="The constitution is promulgated and Mexico stands as one nation.",
    failure="The provinces refuse the constitution and pronounce against Mexico City.",
    dissolution="The Mexican provinces go their own way.",
    crisis="Texas, Yucatán and Zacatecas rise against the central government."),
"brazilian_territory": dict(
    congress="Dom Pedro, who stayed when he was called home to Lisbon, summons a council of procurators of the Brazilian provinces.",
    articles="The provinces form a loose association around Rio de Janeiro, each with its own junta and its own ties to Lisbon.",
    convention="A constituent assembly meets in Rio de Janeiro. Dom Pedro wants a constitution worthy of himself.",
    structure="The assembly's liberals want a federation of free provinces; the emperor and the Coimbra-trained jurists want one empire with a moderating power above all others.",
    compromise="The moderating power would let the emperor dismiss ministers and dissolve the chamber at will.",
    union="The constitution is granted and sworn. One empire stretches from the Amazon to the Plata.",
    failure="The provinces refuse the constitution, and Pernambuco proclaims a Confederation of the Equator.",
    dissolution="The provinces leave Rio de Janeiro to govern themselves.",
    crisis="Farrapos in the south and Cabanos in the north take up arms against the central government."),
}

R["southern"] = dict(
    congress="Delegates of the southern states gather at Montgomery. They share a climate, a plantation economy resting on slavery, and a conviction that each state is sovereign and may leave any union that threatens its institutions.",
    articles="A provisional government is formed at Montgomery. Each state keeps its sovereignty, and the congress governs only by their consent.",
    convention="The Montgomery convention takes the old federal constitution as its model and amends it. Who should execute the laws of the new confederacy?",
    structure="The delegates write state sovereignty into the preamble. Should the central government have only the powers expressly delegated to it, or enough to fight a war?",
    compromise="The draft forbids protective tariffs and federal spending on internal improvements, gives the president a single six-year term and a line-item veto, and expressly protects slavery in the states and in any territory the confederacy acquires.",
    union="The permanent constitution is ratified by the state conventions, and the southern states stand as one confederacy.",
    failure="The state conventions reject the constitution; the states' rights men want no master in Montgomery either.",
    dissolution="The southern congress breaks up, each state once more alone.",
    crisis="A state government defies the confederate congress over conscription and the suspension of habeas corpus, and threatens to make its own peace.")
R["plata"] = dict(
    congress="The Congress of Tucumán declares the independence of the United Provinces of the Río de la Plata. Buenos Aires would lead; the littoral and the interior provinces would follow only as equals.",
    articles="The Pact of the Littoral binds the provinces in a loose league. Buenos Aires keeps the customs house and its revenue; each province is ruled by its own caudillo.",
    convention="A constituent congress meets. The Unitarians of Buenos Aires, Rivadavia's party, want one republic governed from the port; the Federales want sovereign provinces.",
    structure="The Unitarian constitution would make the provinces departments of one republic. Artigas in the Banda Oriental and the caudillos of the interior will only accept a federation.",
    compromise="Who keeps the revenue of the Buenos Aires customs house, and whose ships may use the rivers, divides the port from the provinces.",
    union="The constitution is sworn, modelled on Alberdi's Bases, and the Argentine Confederation becomes one nation.",
    failure="The provinces reject the constitution, as they rejected Rivadavia's, and the caudillos ride again.",
    dissolution="The United Provinces fall apart: the Banda Oriental, Paraguay and the interior go their own ways.",
    crisis="Buenos Aires secedes from the confederation, and the provinces of the littoral raise their militias.")
for g in EXTRA_GROUPS:
    HIST.setdefault(g, [])

# for regions without a history of their own: by the founder's temper
LEAN_TEXT = {
"british": dict(
    congress="Delegates of the colonial assemblies gather in a Continental Congress. They are jealous of their liberties and wary of any power above them.",
    convention="The delegates have come to amend the articles, but many mean to write a new constitution. Who should execute the laws of the union?",
    structure="Some want only a stronger league, others a federal government with real powers of its own."),
"iberian": dict(
    congress="The cabildos of the liberated provinces send their deputies to a general congress. Each province's caudillo watches the others closely.",
    convention="The congress meets to give the nation a constitution. The capital wants a strong government; the provinces want their fueros.",
    structure="The jurists of the capital want one indivisible republic governed through departments; the provinces want a federation."),
"autocratic": dict(
    congress="The councils of the settlements send their representatives to a diet. Many look back to the strong rulers of the old country.",
    convention="The diet meets to settle the constitution. Many want a strong hand at the helm.",
    structure="Should the provinces be governed from the capital, or keep their estates and privileges?"),
"french": dict(
    congress="The colonial assemblies send deputies to a general assembly, full of the language of the rights of man.",
    convention="The assembly meets to give the nation a constitution. Republicans, monarchists and the friends of a strong consul argue in turn.",
    structure="Should the nation be one and indivisible, governed through departments, or a federation of its provinces?"),
"other": dict(
    congress="Representatives of the independent states of the region meet in congress to discuss a common government.",
    convention="The congress meets to give the confederation a constitution. Who should execute its laws?",
    structure="Should the states keep their sovereignty in a loose league, share it in a federation, or give it up to one government?"),
}

GENERIC = dict(
    articles="Articles of Confederation are adopted. The congress can make war and peace, but it cannot tax and it cannot make the states obey.",
    compromise="The large states want seats by population and the small states equal votes. Others want the national government's powers set down, and limited, in law.",
    union="The constitution is ratified, and the confederation becomes a union.",
    failure="The states refuse to ratify the constitution, and the old confederation drags on.",
    dissolution="The confederation can no longer meet. Its states go their own way, gathering into regional leagues.",
    crisis="A state rises against the central government and demands its independence.",
)

# ---------------------------------------------------------------- helpers

def in_mod(key):
    """kind:name:family: is this nation in the build? (see DC_NATIONS in gen_formables.py)"""
    return key.rsplit(":", 1)[1] in ACTIVE

PACK, PACKS, ACTIVE = F["PACK"], F["PACKS"], F["ACTIVE"]
SLOTS = {}      # what this build has to say where the mod leaves a place for a pack: name -> body
def packed(name, make):
    """The body of an effect that names nations. make() writes it for the cultures of this build.
    The mod gets its own, and a call to dc_pack's empty effect NAME_PACK for the cultures of each
    pack; in a pack's build make() is what fills that effect."""
    if PACK:
        SLOTS[name] = make()
        return ""
    SLOTS[name] = ""
    body = make()
    calls = "".join(f"{'else_if' if i else 'if'} = {{\n\tlimit = {{ dc_is_{p} = yes }}\n\t{name}_{p} = yes\n}}\n" for i, p in enumerate(PACKS))
    return calls + ("else = {\n" + ind(body, 1) + "}\n" if body else "")

def slot_files(part, triggers=None, extra=""):
    """the dc_pack_* files: empty in the mod, one pack's in its build. triggers: name -> body"""
    out = {}
    head = f"# generated by tools: don't edit. Empty in Divided Colonies; the submod of this name has the same file with something in it\n"
    clean = lambda t: re.sub(r'(log = "[^"]*)"', lambda m: re.sub(r" ?\[[^\]]*\]", "", m.group(1)) + '"', t)
    for p in [PACK] if PACK else PACKS:
        if SLOTS:
            out[f"common/scripted_effects/dc_pack_{p}_{part}.txt"] = head + "".join(f"{n}_{p} = {{\n{ind(clean(b), 1)}}}\n" for n, b in SLOTS.items())
        if triggers:
            out[f"common/scripted_triggers/dc_pack_{p}_{part}.txt"] = head + "".join(f"{n}_{p} = {{\n{ind(b or 'always = no' + chr(10), 1)}}}\n" for n, b in triggers.items())
    return out

def main_list(path):
    """the list of what the mod's own build wrote: a pack may write over its copy of that"""
    return path.replace(f"{F['_ALL']}.txt", ".txt") if PACK else path

# without the submod these cultures have no nations of their own: a bloc that
# secedes from their union takes a related culture's
STAND_IN = dict(ie="en", wl="en", ct="es", bq="es", it="es", de="nl", cz="nl", hu="nl", ro="nl", yu="nl", gr="nl",
                fi="se", cu="se", lt="se", pl="se", ua="ru")
def fam_test(fam):
    if PACK:
        return f"dc_conf_fam_{fam} = yes"
    pack_of = {f: p for p, fs in PACKS.items() for f in fs}
    others = [f for f, t in STAND_IN.items() if t == fam]
    if not others:
        return f"dc_conf_fam_{fam} = yes"
    # with the pack switched on they have their own
    return f"OR = {{ dc_conf_fam_{fam} = yes " + " ".join(f"AND = {{ dc_conf_fam_{f} = yes NOT = {{ dc_is_{pack_of[f]} = yes }} }}" for f in others) + " }"

# of the culture group that may form Venezuela, Ecuador and so on by decision: their countries have names of their own
OWN_NAMES = ("ct", "bq", "pt")

def leaver_test(fam):
    """whose nations the countries that leave a union take. A culture with none (one the mod doesn't
    know, or East Asian without the submod) gets the Spanish ones, which have the lands' plain names"""
    return f"OR = {{ {fam_test(fam)} dc_conf_fam_other = yes }}" if fam == "es" and not PACK else fam_test(fam)

def tags():
    saved = {}
    for line in read(F["TAG_FILE"]).splitlines():
        if line.strip() and not line.startswith("#") and in_mod(line.split()[0]):
            k, t = line.split()
            saved[k] = t
    out = {}
    for g in GROUP_ORDER:
        for fam in ACTIVE:
            t = GROUP_OWN.get(fam, {}).get(g) or saved.get(f"group:{g}:{fam}")
            if t:
                out[g, fam] = t
    for g, v in EXTRA_GROUPS.items():
        for fam, t in v["own"].items():
            if fam in ACTIVE:
                out[g, fam] = t
    return out

def ind(text, n):
    return "".join(("\t" * n + l) if l.strip() else l for l in text.splitlines(True))

def ai(base, mods):
    """ai_chance with (factor, trigger) modifiers"""
    body = f"factor = {base}\n" + "".join(f"modifier = {{ factor = {f} {t} }}\n" for f, t in mods)
    return "ai_chance = {\n" + ind(body, 1) + "}\n"

def lean_of(fam):
    for lean in ("british", "iberian", "autocratic", "french"):
        if fam in LEANS[lean]:
            return lean
    return "other"

def desc_variants(event, keys):
    """keys: [(trigger, key)], first that applies; made exclusive here"""
    out, before = [], []
    for trig, key in keys:
        # NOT = { A B } is "neither", so a condition of several parts needs its own AND
        cond = trig + "".join(f" NOT = {{ AND = {{ {b} }} }}" for b in before)
        out.append(f"\tdesc = {{\n\t\ttrigger = {{ {cond.strip()} }}\n\t\tdesc = {key}\n\t}}\n")
        if trig:
            before.append(trig)
    return "".join(out)

def flavoured(event, part, scope=""):
    """desc for a central-country event: region history, then temper, then generic"""
    keys = []
    pre = (scope + " = { ") if scope else ""
    post = " }" if scope else ""
    for g in GROUPS:
        if g in HIST and part in R[g]:
            keys.append((f"{pre}dc_conf_hist_{g} = yes{post}", f"{NS}.{event}.d_{g}"))
    if part in LEAN_TEXT["other"]:
        for lean in ("british", "iberian", "autocratic", "french"):
            keys.append((f"{pre}dc_conf_{lean} = yes{post}", f"{NS}.{event}.d_{lean}"))
        keys.append(("", f"{NS}.{event}.d_other"))
    else:
        keys.append(("", f"{NS}.{event}.d"))
    return desc_variants(event, keys)

def flavour_loc(event, part, intro="", outro=""):
    loc = []
    for g in GROUPS:
        if g in HIST and part in R[g]:
            loc.append((f"{NS}.{event}.d_{g}", intro + R[g][part] + outro))
    if part in LEAN_TEXT["other"]:
        for lean, text in LEAN_TEXT.items():
            loc.append((f"{NS}.{event}.d_{lean}", intro + text[part] + outro))
    else:
        loc.append((f"{NS}.{event}.d", intro + GENERIC[part] + outro))
    return loc

def event(eid, title, desc, body, picture="DIPLOMACY_eventPicture", hidden=False, extra=""):
    head = f"country_event = {{\n\tid = {NS}.{eid}\n"
    if hidden:
        head += "\thidden = yes\n"
    else:
        head += f"\ttitle = {NS}.{eid}.t\n" + (desc if desc.startswith("\tdesc") else f"\tdesc = {desc}\n") + f"\tpicture = {picture}\n"
    return head + "\tis_triggered_only = yes\n" + extra + ind(body, 1) + "}\n\n"

def option(name, effect, chance):
    return "option = {\n" + ind(f"name = {name}\n" + effect + chance, 1) + "}\n"

def log(msg):
    return f'hidden_effect = {{ log = "DCF {msg}" }}\n'

# ---------------------------------------------------------------- triggers

def scripted_triggers(T):
    out = ["# generated by tools/gen_confederations.py: don't edit, run it again\n"]
    for fam, f in FAMILIES.items():
        out.append(f"dc_conf_fam_{fam} = {{\n\tOR = {{\n" + "".join(f"\t\tprimary_culture = {c}\n" for c in f["cultures"]) + "\t}\n}\n")
    out.append("# a culture without nations here and without a related culture's\ndc_conf_fam_other = {\n\tNOT = {\n" + "".join(f"\t\tdc_conf_fam_{x} = yes\n" for x in FAMILIES if x in STAND_IN or not any(x in fs for fs in PACKS.values())) + "\t}\n}\n")
    for lean, fams in LEANS.items():
        out.append(f"dc_conf_{lean} = {{\n\tOR = {{\n" + "".join(f"\t\tdc_conf_fam_{x} = yes\n" for x in fams) + "\t}\n}\n")
    # the American Congress of a game that follows history: it does not fall apart, and its states ratify
    out.append("dc_conf_history_holds = {\n\ttag = USA\n\thas_global_flag = dc_rail_on\n}\n")
    for g in GROUPS:
        # a state that may join: independent, a nation of the New World, at home in the group
        out.append(f"""dc_conf_state_{g} = {{
	is_subject = no
	OR = {{
		has_country_flag = dc_regional_nation
		has_country_flag = dc_rev_nation
		is_former_colonial_nation = yes
	}}
	capital_scope = {{ {in_group(g)} }}
	NOT = {{ has_country_flag = dc_conf_central }}
	NOT = {{ has_country_flag = dc_conf_member }}
	NOT = {{ has_country_flag = dc_nat_fights }}
	# a nation that already lives under its own constitution is no longer a state
	NOT = {{ has_country_flag = dc_nat_union }}
}}
""")
        fams = HIST.get(g)
        cond = f"\thas_country_flag = dc_conf_g_{g}\n"
        if fams:
            out.append(f"dc_conf_hist_{g} = {{\n{cond}\tOR = {{\n" + "".join(f"\t\tdc_conf_fam_{x} = yes\n" for x in fams) + "\t}\n}\n")
        else:
            out.append(f"dc_conf_hist_{g} = {{\n\talways = no\n}}\n")
    out.append("""# where the constitution leaves the balance (ROOT: the central country)
dc_conf_loose = {
	NOT = { check_variable = { which = dc_central value = 2 } }
	NOT = { has_country_flag = dc_conf_autocrat }
}
dc_conf_overcentral = {
	OR = {
		check_variable = { which = dc_central value = 5 }
		has_country_flag = dc_conf_autocrat
	}
}
dc_conf_balanced = {
	NOT = { dc_conf_loose = yes }
	NOT = { dc_conf_overcentral = yes }
}
dc_conf_has_states = {
	if = {
		# a congress of its own counts its founder among its states
		limit = { has_country_flag = dc_conf_congress_nation }
		calc_true_if = {
			all_subject_country = { is_subject_of_type = %s }
			amount = 2
		}
	}
	else = {
		any_subject_country = { is_subject_of_type = %s }
	}
}
""" % (SUBJECT, SUBJECT))
    return "".join(out)

# ---------------------------------------------------------------- effects

def scripted_effects(T):
    out = ["# generated by tools/gen_confederations.py: don't edit, run it again\n"]
    take = []
    switch = []
    seat_moves = []
    for g in GROUPS:
        # the founder takes the group's name in its own language, if it has one free
        ifs = []
        for fam in FAMILIES:
            t = T.get((g, fam))
            if t:
                ifs.append(f"""	{'if' if not ifs else 'else_if'} = {{
		limit = {{
			dc_conf_fam_{fam} = yes
			NOT = {{ exists = {t} }}
		}}
		change_tag = {t}
		swap_non_generic_missions = yes
		set_country_flag = changed_from_colonial_nation
		{log(f"took the name {t} for {g}").strip()}
	}}
""")
        out.append(f"dc_conf_take_name_{g} = {{\n" + ind(packed(f"dc_conf_take_name_{g}", lambda: "".join(ifs)), 1) + "}\n")
        take.append(f"\t\tif = {{ limit = {{ has_country_flag = dc_conf_g_{g} }} dc_conf_take_name_{g} = yes }}\n")
        rel = []
        for fam in FAMILIES:
            t = T.get((g, fam))
            if t:
                rel.append(f"""	{'if' if not rel else 'else_if'} = {{
		limit = {{
			dc_conf_fam_{fam} = yes
			NOT = {{ exists = {t} }}
		}}
		event_target:dc_conf_seat = {{ add_core = {t} }}
		release = {t}
		{t} = {{ dc_conf_new_congress_{g} = yes }}
		set_country_flag = dc_conf_new_founder
		set_country_flag = dc_conf_founder_{g}
		{log(f"the congress {t} of {g} is seated").strip()}
	}}
""")
                switch.append(f"\tif = {{ limit = {{ {t} = {{ has_country_flag = dc_conf_new_congress }} }} switch_tag = {t} }}\n")
        seats = SEATS.get(g, [])
        pick = "".join(f"""		{'if' if i == 0 else 'else_if'} = {{
			limit = {{ {p} = {{ owned_by = PREV is_capital = no is_city = yes }} }}
			{p} = {{ save_event_target_as = dc_conf_seat }}
		}}
""" for i, p in enumerate(seats))
        pick += f"""		{'else' if seats else 'if'} = {{
			random_owned_province = {{
				limit = {{ is_capital = no is_city = yes }}
				save_event_target_as = dc_conf_seat
			}}
		}}
"""
        out.append(f"""# the congress, a nation of its own (scope: it; PREV: the founder)
dc_conf_new_congress_{g} = {{
	change_primary_culture = PREV
	change_religion = PREV
	change_government = republic
	set_country_flag = dc_conf_congress_nation
	set_country_flag = dc_conf_new_congress
	set_country_flag = changed_from_colonial_nation
	override_country_name = dc_conf_congress_{g}
	dc_conf_setup_{g} = yes
}}
# what the central country of a new confederation starts with
dc_conf_setup_{g} = {{
	set_country_flag = dc_conf_central
	set_country_flag = dc_conf_g_{g}
	set_country_flag = dc_conf_stage_confederation
	set_variable = {{ which = dc_unity value = 50 }}
	set_variable = {{ which = dc_central value = 0 }}
	if = {{
		limit = {{ NOT = {{ government_rank = 2 }} }}
		set_government_rank = 2
	}}
}}
# the decision's effect: ROOT calls the congress. The congress is seated in one
# of ROOT's cities as a nation of its own and takes ROOT as its first state; a
# founder with a single city, or with no name free, leads it itself.
dc_conf_found_{g} = {{
	set_global_flag = dc_conf_{g}_active
	if = {{
		limit = {{ num_of_cities = 2 }}
{pick}	}}
	if = {{
		limit = {{ has_saved_event_target = dc_conf_seat }}
{ind(packed(f"dc_conf_found_{g}", lambda: "".join(rel)), 2)}	}}
	if = {{
		limit = {{ has_country_flag = dc_conf_new_founder }}
		# the new nation can't send events on its first day
		country_event = {{ id = {NS}.5 days = 1 }}
	}}
	else = {{
		dc_conf_setup_{g} = yes
		country_event = {{ id = {NS}.4 days = 1 }}
		country_event = {{ id = {NS}.1 }}
		country_event = {{ id = {NS}.3 days = 90 }}
	}}
	hidden_effect = {{ log = "DCF congress of {g} founded by [Root.GetName]" }}
}}
""")
        # a state that joins may hold the seat: the congress moves there
        if seats:
            moves = ""
            for i, p in enumerate(seats):
                better = " ".join(f"NOT = {{ capital = {q} }}" for q in seats[:i + 1])
                moves += f"""		{'if' if i == 0 else 'else_if'} = {{
			limit = {{
				{p} = {{ owned_by = ROOT is_city = yes }}
				FROM = {{ {better} }}
			}}
			{p} = {{
				cede_province = FROM
				add_core = FROM
			}}
			FROM = {{
				set_capital = {p}
				every_owned_province = {{
					limit = {{ NOT = {{ province_id = {p} }} }}
					save_event_target_as = dc_conf_old_seat
					PREV = {{
						random_subject_country = {{
							limit = {{ event_target:dc_conf_old_seat = {{ is_core = PREV }} }}
							event_target:dc_conf_old_seat = {{ cede_province = PREV }}
						}}
					}}
				}}
			}}
			{log(f"the congress of {g} moves its seat to {p}").strip()}
		}}
"""
            seat_moves.append(f"""	if = {{
		limit = {{ FROM = {{ has_country_flag = dc_conf_g_{g} }} }}
{moves}	}}
""")
    ends = "".join(f"""	if = {{
		limit = {{ has_country_flag = dc_conf_g_{g} }}
		# a lone nation's congress is its own: it leaves the region's congress alone
		if = {{
			limit = {{ NOT = {{ has_country_flag = dc_nat_single }} }}
			clr_global_flag = dc_conf_{g}_active
			clr_global_flag = dc_conf_{g}_collapsed
			set_global_flag = dc_conf_{g}_$result$
		}}
		if = {{
			# a congress with no union to show for it goes back to its founder
			limit = {{
				has_country_flag = dc_conf_congress_nation
				has_global_flag = dc_conf_{g}_collapsed
			}}
			set_country_flag = dc_conf_dissolve
			every_country = {{
				limit = {{ has_country_flag = dc_conf_founder_{g} }}
				set_country_flag = dc_conf_heir
			}}
		}}
		every_country = {{
			limit = {{ has_country_flag = dc_conf_founder_{g} }}
			clr_country_flag = dc_conf_founder_{g}
		}}
		clr_country_flag = dc_conf_g_{g}
	}}
""" for g in GROUPS)
    rulers = ""
    for (g, ex), (name, dyn, a, d, m) in RULERS.items():
        rulers += f"""	if = {{
		limit = {{
			has_country_flag = dc_conf_exec_{ex}
			dc_conf_hist_{g} = yes
		}}
		define_ruler = {{
			name = {name}
			dynasty = {dyn}
			adm = {a}
			dip = {d}
			mil = {m}
		}}
	}}
"""
    out.append(f"""# a state leaves the confederation (ROOT: the state)
dc_conf_leave = {{
	clr_country_flag = dc_conf_member
	clr_country_flag = dc_conf_ratified
	clr_country_flag = dc_conf_rejected
	set_country_flag = dc_conf_ex_member
	remove_country_modifier = dc_conf_member_state
	remove_country_modifier = dc_mm_militia	# gen_minutemen.py
	grant_independence = yes
	hidden_effect = {{ log = "DCF [Root.GetName] leaves the confederation" }}
}}
# a state is integrated into the union (ROOT: the state); its provinces
# remember it, and keep its cores, for separatists
dc_conf_integrate = {{
	every_owned_province = {{ set_province_flag = dc_conf_old_state }}
	hidden_effect = {{ log = "DCF [Root.GetName] is integrated into the union" }}
	overlord = {{ inherit = PREV }}
}}
# every state that ratified becomes part of the union at once (ROOT: the central
# country). A player's state is not annexed under them: they are asked first
# and lead the union from then on
dc_conf_unite = {{
	every_subject_country = {{
		limit = {{
			is_subject_of_type = {SUBJECT}
			has_country_flag = dc_conf_ratified
			ai = no
		}}
		country_event = {{ id = {NS}.26 }}
	}}
	every_subject_country = {{
		limit = {{
			is_subject_of_type = {SUBJECT}
			has_country_flag = dc_conf_ratified
			ai = yes
		}}
		dc_conf_integrate = yes
	}}
}}
# the end of it all (ROOT: the central country); result = done or collapsed
dc_conf_end = {{
{ends}	clr_country_flag = dc_conf_central
	clr_country_flag = dc_conf_stage_confederation
	clr_country_flag = dc_conf_stage_union
	clr_country_flag = dc_conf_convening
	clr_country_flag = dc_conf_voting
	clr_country_flag = dc_conf_amended
	clr_country_flag = dc_conf_failed
	clr_country_flag = dc_conf_autocrat
	remove_country_modifier = dc_conf_articles
	remove_country_modifier = dc_conf_paralysis
	hidden_effect = {{ log = "DCF the confederation of [Root.GetName] ends" }}
	if = {{
		limit = {{ has_country_flag = dc_conf_dissolve }}
		clr_country_flag = dc_conf_dissolve
		every_subject_country = {{
			limit = {{ is_subject_of_type = {SUBJECT} }}
			dc_conf_leave = yes
		}}
		random_country = {{
			limit = {{ has_country_flag = dc_conf_heir }}
			clr_country_flag = dc_conf_heir
			hidden_effect = {{ log = "DCF the congress goes back to its founder" }}
			inherit = PREV
		}}
	}}
}}
# forget a convention's choices (ROOT: the central country)
dc_conf_clear_choices = {{
{''.join(f"	clr_country_flag = dc_conf_exec_{x}{chr(10)}" for x in EXECUTIVES)}{''.join(f"	clr_country_flag = dc_conf_struct_{x}{chr(10)}" for x in STRUCTURES)}	clr_country_flag = dc_conf_autocrat
	clr_country_flag = dc_conf_convening
	clr_country_flag = dc_conf_voting
}}
# the constitution takes effect (ROOT: the central country)
dc_conf_apply_constitution = {{
	if = {{
		limit = {{ has_country_flag = dc_conf_exec_monarchy }}
		if = {{
			limit = {{ NOT = {{ government = monarchy }} }}
			change_government = monarchy
		}}
		add_government_reform = parliamentary_reform
	}}
	else_if = {{
		limit = {{ has_country_flag = dc_conf_exec_presidential }}
		if = {{
			limit = {{ NOT = {{ government = republic }} }}
			change_government = republic
		}}
		add_government_reform = presidential_reform
		add_government_reform = american_republic	# gen_congress.py
	}}
	else_if = {{
		limit = {{ has_country_flag = dc_conf_exec_parliamentary }}
		if = {{
			limit = {{ NOT = {{ government = republic }} }}
			change_government = republic
		}}
		add_government_reform = parliamentary_reform
	}}
	else_if = {{
		limit = {{ has_country_flag = dc_conf_exec_autocrat }}
		if = {{
			limit = {{ government = monarchy }}
			add_government_reform = autocracy_reform
		}}
		else = {{
			if = {{
				limit = {{ NOT = {{ government = republic }} }}
				change_government = republic
			}}
			add_government_reform = presidential_despot_reform
		}}
	}}
{''.join(f"""	if = {{
		limit = {{ has_country_flag = dc_conf_exec_{x} }}
		add_country_modifier = {{ name = dc_conf_exec_{x} duration = -1 }}
	}}
""" for x in EXECUTIVES)}{''.join(f"""	if = {{
		limit = {{ has_country_flag = dc_conf_struct_{x} }}
		add_country_modifier = {{ name = dc_conf_struct_{x} duration = -1 }}
	}}
""" for x in STRUCTURES[1:])}{rulers}	set_country_flag = dc_army_ask	# the commander in chief may want a word: gen_army.py
	hidden_effect = {{ log = "DCF constitution of [Root.GetName] in force" }}
}}
""")
    # the founder takes the union's name only when the convention is over
    # (constitution ratified, or the articles kept), not at the congress; a
    # lone nation's constitution is its own and keeps its name
    out.append("# after the convention: the union takes its name. A congress of its own\n"
               "# already has the union's tag and drops the congress's name; a founder that\n"
               "# led its congress itself takes the group's name in its language\n"
               "dc_conf_take_name = {\n\tif = {\n\t\tlimit = { has_country_flag = dc_conf_congress_nation }\n\t\trestore_country_name = yes\n\t}\n"
               "\telse_if = {\n\t\tlimit = { NOT = { has_country_flag = dc_nat_single } }\n"
               + "".join(take) + "\t}\n}\n")
    out.append("# a player who calls a congress leads it (ROOT: the founder)\ndc_conf_switch_to_congress = {\n" + ind(packed("dc_conf_switch_to_congress", lambda: "".join(switch)), 1) + "}\n")
    out.append("# a state that joins holds the seat of the congress: it moves there\n"
               "# (ROOT: the state; FROM: the central country)\ndc_conf_take_seat = {\n\tif = {\n"
               "\t\tlimit = {\n\t\t\tFROM = { has_country_flag = dc_conf_congress_nation }\n\t\t\tnum_of_cities = 2\n\t\t}\n"
               + ind("".join(seat_moves), 1) + "\t}\n}\n")
    return "".join(out)

# ---------------------------------------------------------------- decisions

def decisions(loc):
    out = ["# generated by tools/gen_confederations.py: don't edit, run it again\ncountry_decisions = {\n\n"]
    for g, adj in zip(GROUPS, ADJS):
        name = f"dc_conf_{g}_congress"
        hist_mod = f"\t\t\tmodifier = {{ factor = 2 dc_conf_state_{g} = yes OR = {{ " + " ".join(f"dc_conf_fam_{x} = yes" for x in HIST.get(g, [])) + " } }\n" if g in HIST else ""
        out.append(f"""	{name} = {{
		major = yes
		potential = {{
			dc_conf_state_{g} = yes
			NOT = {{ has_global_flag = dc_conf_{g}_active }}
			NOT = {{ has_global_flag = dc_conf_{g}_done }}
			OR = {{
				NOT = {{ has_global_flag = dc_conf_{g}_collapsed }}
				had_global_flag = {{ flag = dc_conf_{g}_collapsed days = 7300 }}
			}}
		}}
		allow = {{
			is_at_war = no
			custom_trigger_tooltip = {{
				tooltip = dc_conf_two_states_tt
				any_country = {{
					dc_conf_state_{g} = yes
					NOT = {{ war_with = ROOT }}
					any_country = {{
						dc_conf_state_{g} = yes
						NOT = {{ war_with = ROOT }}
						NOT = {{ war_with = PREV }}
					}}
				}}
			}}
		}}
		effect = {{
			dc_conf_found_{g} = yes
		}}
		ai_will_do = {{
			factor = 1
{hist_mod}		}}
	}}

""")
        loc.append((f"{name}_title", f"Convene the {adj} Congress"))
        loc.append((f"{name}_desc", f"The independent states of the {adj} lands are too weak to stand alone. We can call their delegates to a congress, bind them together in a confederation and, in time, give it a constitution. The congress will sit as a nation of its own in the region's great city, and every state that joins, ourselves first, will become one of its confederated states. Once a convention has settled its constitution, the congress will take the name of the union."))
    out.append(f"""	dc_conf_convention = {{
		major = yes
		potential = {{
			has_country_flag = dc_conf_central
			has_country_flag = dc_conf_stage_confederation
			NOT = {{ has_country_flag = dc_conf_convening }}
		}}
		allow = {{
			is_at_war = no
			dc_conf_has_states = yes
			custom_trigger_tooltip = {{
				tooltip = dc_conf_convention_tt
				OR = {{
					had_country_flag = {{ flag = dc_conf_stage_confederation days = 1095 }}
					NOT = {{ check_variable = {{ which = dc_unity value = 40 }} }}
				}}
			}}
		}}
		effect = {{
			set_country_flag = dc_conf_convening
			dc_conf_clear_choices = yes
			set_country_flag = dc_conf_convening
			country_event = {{ id = {NS}.10 }}
		}}
		ai_will_do = {{
			factor = 1
			# historically the Articles lasted some years before Philadelphia
			modifier = {{
				factor = 0
				NOT = {{ had_country_flag = {{ flag = dc_conf_stage_confederation days = 1825 }} }}
				check_variable = {{ which = dc_unity value = 30 }}
			}}
		}}
	}}

	dc_conf_devolve = {{
		potential = {{
			has_country_flag = dc_conf_central
			has_country_flag = dc_conf_stage_union
			dc_conf_overcentral = yes
		}}
		allow = {{
			is_at_war = no
			adm_power = 100
		}}
		effect = {{
			add_adm_power = -100
			subtract_variable = {{ which = dc_central value = 2 }}
			change_variable = {{ which = dc_unity value = 10 }}
			clr_country_flag = dc_conf_autocrat
			if = {{
				limit = {{ has_country_modifier = dc_conf_struct_unitary }}
				remove_country_modifier = dc_conf_struct_unitary
				add_country_modifier = {{ name = dc_conf_struct_federal duration = -1 }}
			}}
			if = {{
				limit = {{ has_country_modifier = dc_conf_exec_autocrat }}
				remove_country_modifier = dc_conf_exec_autocrat
			}}
			{log("[Root.GetName] devolves power to the states").strip()}
		}}
		ai_will_do = {{
			factor = 1
			modifier = {{ factor = 0 check_variable = {{ which = dc_unity value = 50 }} }}
			modifier = {{ factor = 3 dc_conf_british = yes }}
			modifier = {{ factor = 0.2 dc_conf_iberian = yes }}
			modifier = {{ factor = 0.2 dc_conf_autocratic = yes }}
			modifier = {{ factor = 0.3 dc_conf_french = yes }}
		}}
	}}

	dc_conf_strengthen = {{
		potential = {{
			has_country_flag = dc_conf_central
			has_country_flag = dc_conf_stage_union
			dc_conf_loose = yes
		}}
		allow = {{
			is_at_war = no
			adm_power = 100
		}}
		effect = {{
			add_adm_power = -100
			change_variable = {{ which = dc_central value = 2 }}
			change_variable = {{ which = dc_unity value = 10 }}
			{log("[Root.GetName] strengthens the national government").strip()}
		}}
		ai_will_do = {{
			factor = 1
			modifier = {{ factor = 0 check_variable = {{ which = dc_unity value = 60 }} }}
		}}
	}}
}}
""")
    loc += [("dc_conf_two_states_tt", "At least two other independent states of the region, not at war with us, could join"),
            ("dc_conf_convention_tt", "The confederation has lasted three years, or its unity is below 40"),
            # the names of the two values, as the game shows them in its tooltips
            ("dc_central", "Power of the central government"),
            ("dc_unity", "Unity of the states"),
            ("dc_conf_convention_title", "Call a Constitutional Convention"),
            ("dc_conf_convention_desc", "The confederation cannot tax, cannot command and cannot keep its states together for long. A convention of the states can give it a constitution: who governs, how much power the union holds, and how the states are represented. The states must then ratify it."),
            ("dc_conf_devolve_title", "Devolve Power to the States"),
            ("dc_conf_devolve_desc", "The union's government has taken too much into its own hands, and the states are restless. Giving back some of their powers may save the union."),
            ("dc_conf_strengthen_title", "Strengthen the National Government"),
            ("dc_conf_strengthen_desc", "The union's government is too weak to govern. It needs its own revenue and the power to enforce its laws.")]
    return "".join(out)

# ---------------------------------------------------------------- events

def events(loc):
    E = [f"namespace = {NS}\n\n# generated by tools/gen_confederations.py: don't edit, run it again\n"
         f"# FROM in a state's event: the central country. dc_unity (0-100) and\n"
         f"# dc_central (<=1 too loose, 2-4 balanced, >=5 too centralised) live on it.\n\n"]
    L = loc.append

    # 4: (hidden) the founder, under its new name, invites the states
    inv = "".join(f"""		if = {{
			limit = {{ has_country_flag = dc_conf_g_{g} }}
			every_country = {{
				limit = {{
					dc_conf_state_{g} = yes
					NOT = {{ war_with = ROOT }}
					NOT = {{ num_of_subjects = 1 }}
				}}
				country_event = {{ id = {NS}.2 }}
			}}
		}}
""" for g in GROUPS)
    E.append(f"""country_event = {{
	id = {NS}.4
	title = {NS}.1.t
	desc = {NS}.1.t
	picture = DIPLOMACY_eventPicture
	hidden = yes
	is_triggered_only = yes
	trigger = {{ has_country_flag = dc_conf_central }}
	immediate = {{
{inv}		hidden_effect = {{ log = "DCF [Root.GetName] invites the states" }}
	}}
	option = {{ name = {NS}.1.a }}
}}

""")

    # its own congress only: two may be founded the same week
    calls = "".join(f"""		if = {{
			limit = {{ has_country_flag = dc_conf_founder_{g} }}
			every_country = {{
				limit = {{
					has_country_flag = dc_conf_new_congress
					has_country_flag = dc_conf_g_{g}
				}}
				country_event = {{ id = {NS}.4 }}
				country_event = {{ id = {NS}.1 }}
				country_event = {{ id = {NS}.3 days = 90 }}
			}}
		}}
""" for g in GROUPS)
    # 5: (hidden) a day after its founding the congress, a nation of its own,
    # takes its founder as its first state and calls the others (ROOT: the founder)
    E.append(f"""country_event = {{
	id = {NS}.5
	title = {NS}.1.t
	desc = {NS}.1.t
	picture = DIPLOMACY_eventPicture
	hidden = yes
	is_triggered_only = yes
	trigger = {{ has_country_flag = dc_conf_new_founder }}
	immediate = {{
		clr_country_flag = dc_conf_new_founder
		# the founder is a state, not a guest: it is not invited
		set_country_flag = dc_conf_member
		add_country_modifier = {{ name = dc_conf_member_state duration = -1 }}
{calls}		# a nation only days old can't take a subject: a few days later
		country_event = {{ id = {NS}.6 days = 3 }}
		hidden_effect = {{ log = "DCF [Root.GetName] is the first state of its congress" }}
		# last: switch_tag moves ROOT with the player
		if = {{
			limit = {{ ai = no }}
			dc_conf_switch_to_congress = yes
		}}
	}}
	option = {{ name = {NS}.1.a }}
}}

""")

    # 6: (hidden) the founder becomes the first state of its congress (ROOT: the founder)
    pair = "".join(f"""		if = {{
			limit = {{ has_country_flag = dc_conf_founder_{g} }}
			every_country = {{
				limit = {{
					has_country_flag = dc_conf_new_congress
					has_country_flag = dc_conf_g_{g}
				}}
				create_subject = {{
					subject_type = {SUBJECT}
					subject = ROOT
				}}
			}}
		}}
""" for g in GROUPS)
    E.append(f"""country_event = {{
	id = {NS}.6
	title = {NS}.1.t
	desc = {NS}.1.t
	picture = DIPLOMACY_eventPicture
	hidden = yes
	is_triggered_only = yes
	immediate = {{
		if = {{
			limit = {{ is_subject = no }}
{pair}		}}
		if = {{
			limit = {{ is_subject = yes }}
			overlord = {{ clr_country_flag = dc_conf_new_congress }}
			hidden_effect = {{ log = "DCF [Root.GetName] is now a state of [Root.Overlord.GetName]" }}
		}}
		else_if = {{
			limit = {{ NOT = {{ check_variable = {{ which = dc_conf_tries value = 5 }} }} }}
			change_variable = {{ which = dc_conf_tries value = 1 }}
			country_event = {{ id = {NS}.6 days = 7 }}
		}}
	}}
	option = {{ name = {NS}.1.a }}
}}

""")

    # 1: the congress opens
    E.append(event(1, None, flavoured(1, "congress"), option(f"{NS}.1.a", "", "")))
    L((f"{NS}.1.t", "The Congress Meets"))
    loc += flavour_loc(1, "congress")
    L((f"{NS}.1.a", "Let the states send their delegates."))

    # 2: invitation to a state
    accept = ai(50, [(2, "culture_group = FROM"), (0.4, "NOT = { culture_group = FROM }"), (1.5, "dc_conf_british = yes"),
                     (0.7, "dc_conf_autocratic = yes")])
    refuse = ai(25, [(1.5, "dc_conf_iberian = yes NOT = { culture_group = FROM }"), (2, "is_at_war = yes")])
    E.append(event(2, None, f"{NS}.2.d",
        option(f"{NS}.2.a", f"""set_country_flag = dc_conf_member
add_country_modifier = {{ name = dc_conf_member_state duration = -1 }}
FROM = {{
	create_subject = {{
		subject_type = {SUBJECT}
		subject = ROOT
	}}
	change_variable = {{ which = dc_unity value = 5 }}
}}
dc_conf_take_seat = yes
{log("[Root.GetName] joins the confederation of [From.GetName]")}""", accept)
        + option(f"{NS}.2.b", f"""set_country_flag = dc_conf_refused
FROM = {{ subtract_variable = {{ which = dc_unity value = 5 }} }}
{log("[Root.GetName] refuses the congress of [From.GetName]")}""", refuse),
        extra="\ttrigger = {\n\t\tis_subject = no\n\t\tFROM = { has_country_flag = dc_conf_central }\n\t}\n"))
    L((f"{NS}.2.t", "An Invitation from [From.GetName]"))
    L((f"{NS}.2.d", "[From.GetName] has called the independent states of the region to a congress, to bind them together in a confederation. Each state would keep its own government, but [From.GetName] would speak for all in war and diplomacy, and in time a convention would write a constitution for them all."))
    L((f"{NS}.2.a", "We will send our delegates."))
    L((f"{NS}.2.b", "We are free, and we will stay so."))

    # 3: the articles in force, or a congress nobody came to
    E.append(event(3, None,
        desc_variants(3, [("dc_conf_has_states = yes", f"{NS}.3.d"), ("", f"{NS}.3.d_none")]),
        option(f"{NS}.3.a", f"""trigger = {{ dc_conf_has_states = yes }}
add_country_modifier = {{ name = dc_conf_articles duration = -1 }}
{log("articles of [Root.GetName] in force")}""", "")
        + option(f"{NS}.3.b", """trigger = { NOT = { dc_conf_has_states = yes } }
add_prestige = -10
dc_conf_end = { result = collapsed }
""", ""), picture="BIG_BOOK_eventPicture",
        extra="\ttrigger = { has_country_flag = dc_conf_central }\n"))
    L((f"{NS}.3.t", "Articles of Confederation"))
    L((f"{NS}.3.d", "The articles are signed and the confederation stands. Its congress can make war and peace, but it cannot tax and it cannot make its states obey; the union is only as strong as their goodwill."))
    L((f"{NS}.3.d_none", "Not one state has answered our call. The congress has adjourned, and there will be no confederation, for now."))
    L((f"{NS}.3.a", "A firm league of friendship."))
    L((f"{NS}.3.b", "We stand alone."))

    # 10: executive
    exec_ai = {
        "monarchy": (10, [(0.5, "dc_conf_british = yes"), (2, "dc_conf_iberian = yes"), (3, "dc_conf_fam_pt = yes"), (3, "dc_conf_autocratic = yes"),
                          (1.5, "dc_conf_french = yes"), (2, "dc_conf_hist_mexican_territory = yes NOT = { has_country_flag = dc_conf_failed }"),
                          (2, "dc_conf_hist_brazilian_territory = yes")]),
        "presidential": (10, [(3, "dc_conf_british = yes"), (2, "dc_conf_spanish = yes"), (3, "dc_conf_hist_american_territory = yes"),
                              (2, "dc_conf_hist_gran_colombian_territory = yes"), (2, "dc_conf_hist_central_american_territory = yes"),
                              (1.5, "dc_conf_french = yes"), (0.5, "dc_conf_autocratic = yes"), (0.3, "dc_conf_fam_pt = yes")]),
        "parliamentary": (10, [(2, "dc_conf_british = yes"), (4, "dc_conf_hist_canadian_territory = yes"), (4, "dc_conf_hist_australia_territory = yes"),
                               (4, "dc_conf_hist_caribbean_territory = yes"), (0.3, "dc_conf_iberian = yes"), (0.3, "dc_conf_autocratic = yes"),
                               (0.5, "dc_conf_french = yes"), (0.3, "dc_conf_hist_american_territory = yes")]),
        "autocrat": (3, [(3, "dc_conf_spanish = yes"), (4, "dc_conf_autocratic = yes"), (4, "dc_conf_french = yes"), (0.1, "dc_conf_british = yes"),
                         (3, "dc_conf_hist_peruvian_territory = yes"), (2, "has_country_flag = dc_conf_failed")]),
    }
    opts = ""
    for x in EXECUTIVES:
        w = WEIGHT[x]
        eff = f"set_country_flag = dc_conf_exec_{x}\n" + (f"change_variable = {{ which = dc_central value = {w} }}\n" if w else "")
        if x == "autocrat":
            eff += "set_country_flag = dc_conf_autocrat\n"
        eff += f"country_event = {{ id = {NS}.11 days = 30 }}\n" + log(f"[Root.GetName] chooses executive {x}")
        opts += option(f"{NS}.10.{x}", eff, ai(*exec_ai[x]))
    E.append(event(10, None, flavoured(10, "convention"), opts, picture="PARLIAMENT_eventPicture",
                   extra="\ttrigger = { has_country_flag = dc_conf_central }\n"))
    L((f"{NS}.10.t", "The Constitutional Convention"))
    loc += flavour_loc(10, "convention")
    L((f"{NS}.10.monarchy", "A constitutional monarch: a crown above the factions."))
    L((f"{NS}.10.presidential", "A president, elected for a term, with powers of his own."))
    L((f"{NS}.10.parliamentary", "A ministry answerable to the legislature."))
    L((f"{NS}.10.autocrat", "One strong man, with the power to save the nation."))

    # 11: structure
    struct_ai = {
        "confederal": (5, [(2, "dc_conf_british = yes"), (3, "dc_conf_hist_caribbean_territory = yes"), (0.3, "dc_conf_autocratic = yes"),
                           (0.5, "dc_conf_iberian = yes"), (0.3, "dc_conf_french = yes"), (0.2, "has_country_flag = dc_conf_amended"),
                           (0.3, "dc_conf_hist_american_territory = yes")]),
        "federal": (10, [(3, "dc_conf_british = yes"), (2, "dc_conf_hist_american_territory = yes"), (2, "dc_conf_hist_canadian_territory = yes"),
                         (2, "dc_conf_hist_australia_territory = yes"), (2, "dc_conf_hist_central_american_territory = yes"),
                         (2, "dc_conf_hist_mexican_territory = yes NOT = { has_country_flag = dc_conf_failed }"),
                         (0.7, "dc_conf_iberian = yes"), (0.5, "dc_conf_french = yes"), (0.5, "dc_conf_autocratic = yes")]),
        "unitary": (6, [(4, "dc_conf_iberian = yes"), (4, "dc_conf_french = yes"), (3, "dc_conf_autocratic = yes"), (0.2, "dc_conf_british = yes"),
                        (3, "dc_conf_hist_mexican_territory = yes has_country_flag = dc_conf_failed"), (2, "has_country_flag = dc_conf_autocrat")]),
    }
    opts = ""
    for x in STRUCTURES:
        w = WEIGHT[x]
        eff = f"set_country_flag = dc_conf_struct_{x}\n" + (f"change_variable = {{ which = dc_central value = {w} }}\n" if w else "")
        eff += f"country_event = {{ id = {NS}.{24 if x == 'confederal' else 12} days = 30 }}\n" + log(f"[Root.GetName] chooses structure {x}")
        opts += option(f"{NS}.11.{x}", eff, ai(*struct_ai[x]))
    E.append(event(11, None, flavoured(11, "structure"), opts, picture="PARLIAMENT_eventPicture",
                   extra="\ttrigger = { has_country_flag = dc_conf_central }\n"))
    L((f"{NS}.11.t", "The Powers of the Union"))
    loc += flavour_loc(11, "structure")
    L((f"{NS}.11.confederal", "Amend the articles: the states remain sovereign."))
    L((f"{NS}.11.federal", "A federal union: the nation supreme in its sphere, the states in theirs."))
    L((f"{NS}.11.unitary", "One nation, one government: the states become its provinces."))

    # 12: representation and rights
    comp_ai = {
        "compromise": (10, [(3, "dc_conf_british = yes"), (2, "dc_conf_hist_american_territory = yes"), (2, "dc_conf_hist_canadian_territory = yes"),
                            (2, "dc_conf_hist_australia_territory = yes"), (0.5, "has_country_flag = dc_conf_autocrat")]),
        "states": (6, [(2, "dc_conf_hist_caribbean_territory = yes"), (0.5, "dc_conf_iberian = yes"), (0.3, "dc_conf_autocratic = yes"),
                       (0.3, "dc_conf_french = yes")]),
        "national": (6, [(3, "dc_conf_iberian = yes"), (3, "dc_conf_french = yes"), (3, "dc_conf_autocratic = yes"), (0.3, "dc_conf_british = yes"),
                         (2, "has_country_flag = dc_conf_autocrat")]),
    }
    eff12 = {
        "compromise": "change_variable = { which = dc_unity value = 10 }\n",
        "states": "subtract_variable = { which = dc_central value = 1 }\nchange_variable = { which = dc_unity value = 5 }\n",
        "national": "change_variable = { which = dc_central value = 1 }\nsubtract_variable = { which = dc_unity value = 5 }\n",
    }
    opts = "".join(option(f"{NS}.12.{x}", eff12[x] + f"country_event = {{ id = {NS}.13 }}\n" + log(f"[Root.GetName] chooses {x}"), ai(*comp_ai[x]))
                   for x in ("compromise", "states", "national"))
    E.append(event(12, None, flavoured(12, "compromise"), opts, picture="PARLIAMENT_eventPicture",
                   extra="\ttrigger = { has_country_flag = dc_conf_central }\n"))
    L((f"{NS}.12.t", "Representation and Rights"))
    loc += flavour_loc(12, "compromise")
    L((f"{NS}.12.compromise", "A compromise: one house for the people, one for the states."))
    L((f"{NS}.12.states", "Write down the states' rights, and limit the union to its listed powers."))
    L((f"{NS}.12.national", "The nation's law is supreme, and its revenue is its own."))

    # 13: the constitution goes to the states
    E.append(event(13, None, "", f"""immediate = {{
	set_country_flag = dc_conf_voting
	set_variable = {{ which = dc_ratified value = 1 }}
	set_variable = {{ which = dc_rejected value = 0 }}
	every_subject_country = {{
		limit = {{ is_subject_of_type = {SUBJECT} }}
		clr_country_flag = dc_conf_ratified
		clr_country_flag = dc_conf_rejected
		country_event = {{ id = {NS}.20 }}
	}}
	country_event = {{ id = {NS}.21 days = 120 }}
	{log("[Root.GetName] sends the constitution to the states").strip()}
}}
option = {{ name = {NS}.13.a }}
""", hidden=True))

    # 20: a state ratifies or not (FROM: the central country)
    ratify = ai(60, [(1.5, "FROM = { dc_conf_balanced = yes }"), (1.3, "dc_conf_british = yes"), (1.3, "culture_group = FROM")])
    reject = ai(25, [(3, "FROM = { check_variable = { which = dc_central value = 5 } }"), (2, "FROM = { check_variable = { which = dc_central value = 7 } }"),
                     (2, "FROM = { has_country_flag = dc_conf_autocrat }"), (1.5, "dc_conf_iberian = yes"), (1.2, "dc_conf_autocratic = yes"),
                     (2, "NOT = { culture_group = FROM }"), (0.7, "dc_conf_british = yes"), (1.5, "liberty_desire = 50"),
                     (0, "FROM = { dc_conf_history_holds = yes }")])
    vote = lambda flag, var, word: f"""if = {{
	limit = {{ FROM = {{ has_country_flag = dc_conf_voting }} }}
	set_country_flag = {flag}
	FROM = {{ change_variable = {{ which = {var} value = 1 }} }}
}}
{log(f"[Root.GetName] {word} the constitution of [From.GetName]")}"""
    E.append(event(20, None, desc_variants(20, [("FROM = { dc_conf_overcentral = yes }", f"{NS}.20.d_central"),
                                                 ("FROM = { dc_conf_loose = yes }", f"{NS}.20.d_loose"), ("", f"{NS}.20.d")]),
                   option(f"{NS}.20.a", vote("dc_conf_ratified", "dc_ratified", "ratifies"), ratify)
                   + option(f"{NS}.20.b", vote("dc_conf_rejected", "dc_rejected", "rejects"), reject),
                   picture="DIPLOMACY_SIGNING_eventPicture", extra="\ttrigger = { is_subject_of = FROM }\n"))
    L((f"{NS}.20.t", "The Ratification Debate"))
    L((f"{NS}.20.d", "The convention called by [From.GetName] has sent us its constitution. Our own convention must decide whether we enter the union on its terms. If enough states refuse, the constitution fails, and those who refuse may find themselves outside the union."))
    L((f"{NS}.20.d_central", "The convention called by [From.GetName] has sent us its constitution, and it leaves little of our own government standing: our laws, our revenue and our militia would all answer to the capital. If we refuse, we may find ourselves outside the union, but at least we will be our own masters."))
    L((f"{NS}.20.d_loose", "The convention called by [From.GetName] has sent us its constitution. It asks little of us: our own laws and our own revenue stay ours. Our convention must decide whether to ratify."))
    L((f"{NS}.20.a", "Ratify."))
    L((f"{NS}.20.b", "Reject it."))

    # 21: the tally; 22-25 what came of it
    E.append(event(21, None, "", f"""trigger = {{ has_country_flag = dc_conf_voting }}
immediate = {{
	clr_country_flag = dc_conf_voting
	set_variable = {{ which = dc_tmp which = dc_rejected }}
	multiply_variable = {{ which = dc_tmp value = 2 }}
	{log("tally of [Root.GetName]").strip()}
	if = {{
		# two in three ratified: those who did not go their own way
		limit = {{ check_variable = {{ which = dc_ratified which = dc_tmp }} }}
		country_event = {{ id = {NS}.22 }}
	}}
	else_if = {{
		# too much centralisation: the refusers secede, the rest unite anyway
		limit = {{ dc_conf_overcentral = yes }}
		country_event = {{ id = {NS}.25 }}
	}}
	else = {{
		country_event = {{ id = {NS}.23 }}
	}}
}}
option = {{ name = {NS}.21.a }}
""", hidden=True))

    unite = f"""every_subject_country = {{
	limit = {{
		is_subject_of_type = {SUBJECT}
		has_country_flag = dc_conf_rejected
	}}
	dc_conf_leave = yes
}}
every_subject_country = {{
	limit = {{
		is_subject_of_type = {SUBJECT}
		NOT = {{ has_country_flag = dc_conf_ratified }}
	}}
	set_country_flag = dc_conf_ratified
}}
clr_country_flag = dc_conf_stage_confederation
set_country_flag = dc_conf_stage_union
remove_country_modifier = dc_conf_articles
dc_conf_apply_constitution = yes
dc_conf_take_name = yes
dc_nat_begin = yes
dc_conf_unite = yes
"""
    E.append(event(22, None, flavoured(22, "union"), option(f"{NS}.22.a", unite + "add_prestige = 20\nchange_variable = { which = dc_unity value = 10 }\n", ""),
                   picture="CONSTITUTION_eventPicture"))
    L((f"{NS}.22.t", "The Constitution is Ratified"))
    loc += flavour_loc(22, "union", outro="\\n\\nThe states that refused it are no longer part of the union. The others give up their seats in the old congress: from today they are one country. Their lands come in as territories: make them states to govern them in full.")
    L((f"{NS}.22.a", "A more perfect union."))

    E.append(event(23, None, flavoured(23, "failure"), option(f"{NS}.23.a", """subtract_variable = { which = dc_unity value = 15 }
dc_conf_clear_choices = yes
set_country_flag = dc_conf_failed
clr_country_flag = dc_conf_stage_confederation
set_country_flag = dc_conf_stage_confederation
every_subject_country = { clr_country_flag = dc_conf_rejected clr_country_flag = dc_conf_ratified }
add_stability = -1
""", ""), picture="FAILED_REVOLUTION_eventPicture"))
    L((f"{NS}.23.t", "The Constitution Fails"))
    loc += flavour_loc(23, "failure", outro="\\n\\nThe confederation goes on as before, weaker than ever. We may try another convention in a few years.")
    L((f"{NS}.23.a", "We will try again."))

    E.append(event(24, None, f"{NS}.24.d", option(f"{NS}.24.a", """change_variable = { which = dc_unity value = 10 }
dc_conf_clear_choices = yes
set_country_flag = dc_conf_amended
dc_conf_take_name = yes
clr_country_flag = dc_conf_stage_confederation
set_country_flag = dc_conf_stage_confederation
""", ""), picture="BIG_BOOK_eventPicture"))
    L((f"{NS}.24.t", "The Articles Amended"))
    L((f"{NS}.24.d", "The convention has decided to keep the confederation as it is, with a few amendments. The states are content, for now: none of them has given up anything. But the confederation is no better able to tax or to command than it was before."))
    L((f"{NS}.24.a", "The states remain sovereign."))

    E.append(event(25, None, flavoured(25, "crisis"), option(f"{NS}.25.a", unite + "add_stability = -1\nsubtract_variable = { which = dc_unity value = 10 }\n", ""),
                   picture="CIVIL_WAR_eventPicture"))
    L((f"{NS}.25.t", "The States Secede"))
    loc += flavour_loc(25, "crisis", intro="Too many states have refused the constitution, and they will not stay in a union that would rule them from the capital. ", outro="\\n\\nThe states that ratified will unite under the constitution; the others are gone.")
    L((f"{NS}.25.a", "Then we will unite without them."))

    # 26: a player's state joins the union and the player goes with it (ROOT: the state)
    E.append(event(26, None, f"{NS}.26.d", f"""immediate = {{
	hidden_effect = {{ overlord = {{ save_event_target_as = dc_conf_home }} }}
}}
option = {{
	name = {NS}.26.a
	hidden_effect = {{
		event_target:dc_conf_home = {{ country_event = {{ id = {NS}.27 days = 1 }} }}
		log = "DCF the player's state joins the union"
	}}
	# last: switch_tag moves ROOT with the player
	switch_tag = event_target:dc_conf_home
}}
""", picture="CONSTITUTION_eventPicture", extra=f"\ttrigger = {{\n\t\tis_subject_of_type = {SUBJECT}\n\t\toverlord = {{ has_country_flag = dc_conf_stage_union }}\n\t}}\n"))
    L((f"{NS}.26.t", "Our State Joins the Union"))
    L((f"{NS}.26.d", "The constitution is in force, and our state is part of one country with all the others. Our delegates take their seats in the national legislature, and what was decided here will now be decided there, with us."))
    L((f"{NS}.26.a", "We are one nation now."))
    # 27: (hidden) the day after, that state comes in like the rest
    E.append(event(27, None, "", f"immediate = {{ dc_conf_unite = yes }}\noption = {{ name = {NS}.27.a }}\n", hidden=True))

    # 30: yearly, for the central country
    E.append(event(30, None, "", f"""trigger = {{ has_country_flag = dc_conf_central }}
immediate = {{
	if = {{
		limit = {{ has_country_flag = dc_conf_stage_confederation }}
		subtract_variable = {{ which = dc_unity value = 2 }}
		if = {{
			limit = {{ has_country_flag = dc_conf_amended }}
			subtract_variable = {{ which = dc_unity value = 2 }}
		}}
		if = {{
			# the long war may wear the Congress down, but history keeps it together until the constitution
			limit = {{ dc_conf_history_holds = yes NOT = {{ check_variable = {{ which = dc_unity value = 30 }} }} }}
			set_variable = {{ which = dc_unity value = 30 }}
		}}
		if = {{
			# a lone nation has no states by design: only a league nobody joined collapses
			limit = {{ NOT = {{ dc_conf_has_states = yes }} NOT = {{ has_country_flag = dc_nat_single }} }}
			dc_conf_end = {{ result = collapsed }}
		}}
		else_if = {{
			limit = {{ NOT = {{ check_variable = {{ which = dc_unity value = 20 }} }} }}
			country_event = {{ id = {NS}.40 }}
		}}
		else_if = {{
			limit = {{ NOT = {{ has_country_flag = dc_conf_convening }} }}
			random_list = {{
				30 = {{ country_event = {{ id = {NS}.31 }} }}
				70 = {{ }}
			}}
		}}
	}}
	else_if = {{
		limit = {{ has_country_flag = dc_conf_stage_union }}
		# the states came in with the constitution; this is for any still outside
		dc_conf_unite = yes
		if = {{
			limit = {{ dc_conf_loose = yes }}
			subtract_variable = {{ which = dc_unity value = 2 }}
			random_list = {{
				25 = {{ country_event = {{ id = {NS}.31 }} }}
				75 = {{ }}
			}}
		}}
		else_if = {{
			limit = {{ dc_conf_overcentral = yes }}
			subtract_variable = {{ which = dc_unity value = 3 }}
			random_list = {{
				30 = {{ country_event = {{ id = {NS}.50 }} }}
				70 = {{ }}
			}}
		}}
		else = {{
			change_variable = {{ which = dc_unity value = 4 }}
		}}
		if = {{
			limit = {{ NOT = {{ check_variable = {{ which = dc_unity value = 10 }} }} }}
			if = {{
				limit = {{ dc_conf_loose = yes }}
				country_event = {{ id = {NS}.40 }}
			}}
			else = {{
				country_event = {{ id = {NS}.45 }}
			}}
		}}
		else_if = {{
			limit = {{
				NOT = {{ dc_conf_has_states = yes }}
				check_variable = {{ which = dc_unity value = 70 }}
				OR = {{
					dc_conf_balanced = yes
					had_country_flag = {{ flag = dc_conf_stage_union days = 10950 }}
				}}
			}}
			country_event = {{ id = {NS}.60 }}
		}}
	}}
	if = {{
		limit = {{ check_variable = {{ which = dc_unity value = 101 }} }}
		set_variable = {{ which = dc_unity value = 100 }}
	}}
	if = {{
		limit = {{ NOT = {{ check_variable = {{ which = dc_unity value = 0 }} }} }}
		set_variable = {{ which = dc_unity value = 0 }}
	}}
	{log("pulse [Root.GetName]").strip()}
}}
option = {{ name = {NS}.30.a }}
""", hidden=True))

    # 31: paralysis
    E.append(event(31, None, f"{NS}.31.d",
        option(f"{NS}.31.a", "subtract_variable = { which = dc_unity value = 5 }\nadd_country_modifier = { name = dc_conf_paralysis duration = 730 }\n",
               ai(10, [(2, "dc_conf_british = yes"), (0.5, "NOT = { years_of_income = 1 }")]))
        + option(f"{NS}.31.b", "add_years_of_income = -0.25\nchange_variable = { which = dc_unity value = 3 }\n",
                 ai(10, [(0, "NOT = { years_of_income = 0.5 }")]))
        + option(f"{NS}.31.c", "add_prestige = -10\nchange_variable = { which = dc_central value = 1 }\n",
                 ai(5, [(3, "dc_conf_iberian = yes"), (3, "dc_conf_autocratic = yes"), (2, "dc_conf_french = yes"), (0.3, "dc_conf_british = yes")])),
        picture="COURT_eventPicture", extra="\ttrigger = { has_country_flag = dc_conf_central }\n"))
    L((f"{NS}.31.t", "Paralysis in Congress"))
    L((f"{NS}.31.d", "Congress has asked the states for money and men. Most have not answered, some have sent half, and one has sent a letter explaining why it owes nothing. The army is unpaid, the creditors are at the door, and the states quarrel over tariffs and borders."))
    L((f"{NS}.31.a", "We can do nothing without them."))
    L((f"{NS}.31.b", "Pay it from our own treasury."))
    L((f"{NS}.31.c", "Send troops to collect what is owed."))

    # 32: a player is asked for the convention: the computer takes the decision dc_conf_convention by itself, but a player may
    # not know of it, and a Congress that waits too long falls apart
    E.append(event(32, None, f"{NS}.32.d",
        "immediate = {\n\tclr_country_flag = dc_conf_asked\n\tset_country_flag = dc_conf_asked\n}\n"
        + option(f"{NS}.32.a", "set_country_flag = dc_conf_convening\ndc_conf_clear_choices = yes\nset_country_flag = dc_conf_convening\n" + f"country_event = {{ id = {NS}.10 }}\n" + log("the player calls a convention"), "")
        + option(f"{NS}.32.b", "custom_tooltip = dc_conf_wait_tt\n" + log("the player lets the convention wait"), ""),
        picture="DEBATE_REPUBLICAN_eventPicture", extra="""\ttrigger = {
\t\tai = no
\t\thas_country_flag = dc_conf_central
\t\thas_country_flag = dc_conf_stage_confederation
\t\tNOT = { has_country_flag = dc_conf_convening }
\t\tis_at_war = no
\t\tdc_conf_has_states = yes
\t\tOR = {
\t\t\thad_country_flag = { flag = dc_conf_stage_confederation days = 1095 }
\t\t\tNOT = { check_variable = { which = dc_unity value = 40 } }
\t\t}
\t\tOR = {
\t\t\tNOT = { has_country_flag = dc_conf_asked }
\t\t\thad_country_flag = { flag = dc_conf_asked days = 365 }
\t\t}
\t}
\tmean_time_to_happen = { days = 1 }
""").replace("\tis_triggered_only = yes\n", ""))
    L((f"{NS}.32.t", "A Constitution for the States?"))
    L((f"{NS}.32.d", "The war is over, and so is the one thing on which the states agreed. Congress may ask them for money, but it cannot make them pay, and every year fewer of them trouble to answer. Some of its members want the states to send delegates to a convention and give the union a constitution: who governs, how much power the union holds, and how the states are represented. The states would then have to ratify it. Others think that the Articles will do."))
    L((f"{NS}.32.a", "Call a convention of the states."))
    L((f"{NS}.32.b", "Not yet. The Articles will do for now."))
    L(("dc_conf_wait_tt", "The states drift apart a little more every year. If their unity falls below 20, the Congress may break up.\\nWe will be asked again in a year, and can call the convention at any time with a decision."))

    # 40: the confederation dissolves; 41: a state looks for friends
    E.append(event(40, None, flavoured(40, "dissolution"), option(f"{NS}.40.a", f"""every_subject_country = {{
	limit = {{ is_subject_of_type = {SUBJECT} }}
	dc_conf_leave = yes
	country_event = {{ id = {NS}.41 days = 30 }}
}}
add_prestige = -25
add_stability = -1
dc_conf_end = {{ result = collapsed }}
""", ""), picture="CIVIL_WAR_eventPicture", extra="\ttrigger = { has_country_flag = dc_conf_central }\n"))
    L((f"{NS}.40.t", "The Confederation Dissolves"))
    loc += flavour_loc(40, "dissolution")
    L((f"{NS}.40.a", "Every state for itself."))

    E.append(event(41, None, f"{NS}.41.d",
        option(f"{NS}.41.a", """set_country_flag = dc_conf_bloc_leader
every_country = {
	limit = {
		has_country_flag = dc_conf_ex_member
		is_subject = no
		is_neighbor_of = ROOT
		culture_group = ROOT
		NOT = { has_country_flag = dc_conf_bloc_leader }
		NOT = { has_country_flag = dc_conf_bloc_member }
		NOT = { war_with = ROOT }
	}
	set_country_flag = dc_conf_bloc_member
	create_alliance = ROOT
	add_opinion = { who = ROOT modifier = dc_conf_regional_league }
}
""" + log("[Root.GetName] leads a regional league"), ai(60, []))
        + option(f"{NS}.41.b", "add_prestige = 5\n", ai(40, [])),
        extra="\ttrigger = {\n\t\tis_subject = no\n\t\tNOT = { has_country_flag = dc_conf_bloc_member }\n\t}\n"))
    L((f"{NS}.41.t", "A Regional League"))
    L((f"{NS}.41.d", "The confederation is gone, but its neighbours still need one another. We could gather the states around us that share our people and our interests into a regional league."))
    L((f"{NS}.41.a", "Bring our neighbours together."))
    L((f"{NS}.41.b", "We have had enough of leagues."))
    L(("dc_conf_regional_league", "Regional League"))

    # 45: the union collapses
    E.append(event(45, None, f"{NS}.45.d", option(f"{NS}.45.a", f"""every_subject_country = {{
	limit = {{ is_subject_of_type = {SUBJECT} }}
	dc_conf_leave = yes
}}
clr_country_flag = dc_nat_union
every_owned_province = {{
	limit = {{
		has_province_flag = dc_conf_old_state
		is_capital = no
	}}
	random_list = {{
		40 = {{ spawn_rebels = {{ type = nationalist_rebels size = 1 }} }}
		60 = {{ add_nationalism = 10 }}
	}}
}}
add_stability = -2
dc_conf_end = {{ result = collapsed }}
""", ""), picture="CIVIL_WAR_eventPicture", extra="\ttrigger = { has_country_flag = dc_conf_central }\n"))
    L((f"{NS}.45.t", "The Union Collapses"))
    L((f"{NS}.45.d", "The union has lost every claim on its people's loyalty. The states that were never integrated declare themselves free, and in the provinces of the old states separatists take up arms to restore them."))
    L((f"{NS}.45.a", "We will fight for what is left."))

    # 50: secession crisis in an over-centralised union
    E.append(event(50, None, flavoured(50, "crisis"),
        option(f"{NS}.50.a", f"""if = {{
	limit = {{ any_subject_country = {{ is_subject_of_type = {SUBJECT} }} }}
	random_subject_country = {{
		limit = {{ is_subject_of_type = {SUBJECT} }}
		clr_country_flag = dc_conf_ratified
		declare_war_with_cb = {{
			who = ROOT
			casus_belli = cb_independence_war
		}}
		{log("[Root.GetName] fights for independence").strip()}
	}}
}}
else = {{
	random_owned_province = {{
		limit = {{
			has_province_flag = dc_conf_old_state
			is_capital = no
		}}
		spawn_rebels = {{ type = nationalist_rebels size = 2 }}
	}}
}}
subtract_variable = {{ which = dc_unity value = 5 }}
""", ai(10, [(2, "dc_conf_iberian = yes"), (2, "dc_conf_autocratic = yes"), (2, "dc_conf_french = yes"), (0.3, "dc_conf_british = yes")]))
        + option(f"{NS}.50.b", """subtract_variable = { which = dc_central value = 1 }
change_variable = { which = dc_unity value = 5 }
add_prestige = -15
""" + log("[Root.GetName] concedes autonomy"), ai(10, [(3, "dc_conf_british = yes"), (0.5, "dc_conf_iberian = yes"), (0.5, "dc_conf_autocratic = yes")]))
        + option(f"{NS}.50.c", f"""if = {{
	limit = {{ any_subject_country = {{ is_subject_of_type = {SUBJECT} }} }}
	random_subject_country = {{
		limit = {{ is_subject_of_type = {SUBJECT} }}
		dc_conf_leave = yes
	}}
}}
change_variable = {{ which = dc_unity value = 10 }}
add_stability = -1
""", ai(4, [(0.5, "dc_conf_iberian = yes")])),
        picture="CIVIL_WAR_eventPicture", extra="\ttrigger = { has_country_flag = dc_conf_central }\n"))
    L((f"{NS}.50.t", "Secession Crisis"))
    loc += flavour_loc(50, "crisis")
    L((f"{NS}.50.a", "The union is indivisible. Crush them."))
    L((f"{NS}.50.b", "Give the states back some of their powers."))
    L((f"{NS}.50.c", "Let them go."))

    # 60: a lasting union
    E.append(event(60, None, f"{NS}.60.d", option(f"{NS}.60.a", """add_country_modifier = { name = dc_conf_stable_union duration = 7300 }
add_prestige = 25
add_stability = 1
# the union lives on: its politics go on in dc_nat
dc_nat_begin = yes
dc_conf_end = { result = done }
""", ""), picture="CONSTITUTION_eventPicture", extra="\ttrigger = { has_country_flag = dc_conf_central }\n"))
    L((f"{NS}.60.t", "A Lasting Union"))
    L((f"{NS}.60.d", "A generation has passed under the constitution. The old states are provinces of one nation now, their quarrels settled in its courts and its legislature instead of on the battlefield."))
    L((f"{NS}.60.a", "E pluribus unum."))
    return "".join(E)

# ---------------------------------------------------------------- the rest

def subject_type():
    return f"""# generated by tools/gen_confederations.py: don't edit, run it again
# A state of a confederation: it keeps its own government and follows the
# congress to war. It is integrated by the confederation's events, not annexed.
{SUBJECT} = {{
	copy_from = vassal
	count = vassal

	sprite = GFX_icon_vassal
	diplomacy_overlord_sprite = GFX_diplomacy_leadvassal
	diplomacy_subject_sprite = GFX_diplomacy_amvassal

	can_be_annexed = no
	max_government_rank = 3
	pays_overlord = 0.25
	liberty_desire_development_ratio = 0.1
}}
"""

def modifiers():
    M = {
        "dc_conf_articles": {"global_tax_modifier": -0.1, "stability_cost_modifier": 0.1, "diplomatic_reputation": 1},
        "dc_conf_paralysis": {"global_tax_modifier": -0.15, "production_efficiency": -0.1},
        "dc_conf_member_state": {"liberty_desire": -10},
        "dc_conf_exec_monarchy": {"legitimacy": 0.5, "prestige": 0.5},
        "dc_conf_exec_presidential": {"republican_tradition": 0.3, "administrative_efficiency": 0.05},
        "dc_conf_exec_parliamentary": {"stability_cost_modifier": -0.1, "global_unrest": -1},
        "dc_conf_exec_autocrat": {"yearly_absolutism": 0.5, "land_morale": 0.1, "global_unrest": 2},
        "dc_conf_struct_federal": {"core_creation": -0.1, "reduced_liberty_desire": 10},
        "dc_conf_struct_unitary": {"administrative_efficiency": 0.05, "global_tax_modifier": 0.1, "global_unrest": 2},
        "dc_conf_stable_union": {"stability_cost_modifier": -0.15, "global_unrest": -1, "prestige": 1},
    }
    out = "# generated by tools/gen_confederations.py: don't edit, run it again\n\n"
    for k, v in M.items():
        out += f"{k} = {{\n" + "".join(f"\t{a} = {b}\n" for a, b in v.items()) + "}\n\n"
    names = {"dc_conf_articles": "Articles of Confederation", "dc_conf_paralysis": "Paralysis in Congress",
             "dc_conf_member_state": "Confederated State", "dc_conf_exec_monarchy": "Constitutional Crown",
             "dc_conf_exec_presidential": "Presidential Constitution", "dc_conf_exec_parliamentary": "Responsible Ministry",
             "dc_conf_exec_autocrat": "Strong Man", "dc_conf_struct_federal": "Federal Union",
             "dc_conf_struct_unitary": "Unitary State", "dc_conf_stable_union": "A Lasting Union"}
    return out, list(names.items())

def opinion_modifiers():
    return """# generated by tools/gen_confederations.py: don't edit, run it again
dc_conf_regional_league = {
	opinion = 50
	yearly_decay = 1
}
"""

def on_actions():
    return f"""# generated by tools/gen_confederations.py: don't edit, run it again
# on_yearly_pulse_5 is empty in the game, so this does not replace anything
# even if the game took one file's list over another's.
on_yearly_pulse_5 = {{
	events = {{
		{NS}.30
		dc_nat.1
		dc_rev.1	# gen_revolutions.py
		dc_rev.25	# the same
	}}
}}
"""

def test_script(path):
    """A console script: `run conf_test.txt`. Makes test states and founds both confederations."""
    saved = {}
    for line in read(F["TAG_FILE"]).splitlines():
        if line.strip() and not line.startswith("#") and in_mod(line.split()[0]):
            k, t = line.split()
            saved[k] = t
    regions = F["colonial_regions"]()
    groups = F["province_groups"]()
    plan = [("american_territory", "en", "english", ["virginia", "massachusetts", "pennsylvania", "newyork"]),
            ("gran_colombian_territory", "es", "castillian", ["colombia", "venezuela", "quito"])]
    out = ["# Divided Colonies confederation test: run conf_test.txt (in any country)\n"]
    founders = []
    for g, fam, culture, regs in plan:
        states = []
        for r in regs:
            tag = saved[f"region:colonial_{r}:{fam}"]
            provs = [p for p in regions[f"colonial_{r}"]["provinces"] if p in set(groups[g])][:3]
            out.append(f"# {tag}: colonial_{r}, provinces {provs}\n")
            for p in provs:
                out.append(f"{p} = {{ cede_province = ROOT add_core = {tag} }}\n")
            out.append(f"release = {tag}\n")
            out.append(f"{tag} = {{ change_primary_culture = {culture} set_country_flag = dc_regional_nation "
                       f"every_owned_province = {{ change_culture = {culture} }} "
                       f"if = {{ limit = {{ capital_scope = {{ province_group = {g} }} dc_conf_state_{g} = yes }} log = \"DCT ok {tag} eligible for {g}\" }} }}\n")
            states.append(tag)
        founders.append((g, states))
    for g, states in founders:
        out.append(f"{states[0]} = {{ dc_conf_found_{g} = yes }}\n")
        out.append(f"if = {{ limit = {{ has_global_flag = dc_conf_{g}_active }} log = \"DCT ok {g} congress active\" }}\n")
    with open(path, "w", encoding="cp1252", newline="\n") as f:
        f.write("".join(out))
    return founders

# ================================================================ the life of a nation
# After the constitution: a union keeps a yearly pulse of sectional tension
# (dc_tension 0-100) fed by the balance of its constitution (dc_central) and
# its culture's temper. Crises come and go; at the top a bloc of states
# secedes and a civil war decides whether it stays out. Plus flavour: Mexico's
# federalists and centralists, the Plata's Unitarians and Federales, the
# Portuguese court in Brazil, California and Alaska. Namespace dc_nat.

NN = "dc_nat"

# secession blocs per confederation, in order of likelihood: (key, regions,
# preferred tags). The others: each colonial region of the group.
BLOCS = {
    "american_territory": [("south", EXTRA_GROUPS["southern"]["regions"], ["DIX"]),
                           ("newengland", ["massachusetts", "connecticut", "rhodeisland", "newhampshire", "maine", "vermont"], [])],
    "southern": [("texas", ["texas"], ["TEX"]), ("louisiana", ["louisiana"], [])],
    "mexican_territory": [("texas", ["texas"], ["TEX"]), ("yucatan", ["yucatan"], ["YUC"]), ("california", ["california"], ["CAL"])],
    "plata": [("banda", ["uruguay"], ["URU"]), ("paraguay", ["paraguay"], ["PRG"])],
}
BLOC_NAMES = {"south": "the Southern States", "newengland": "New England", "texas": "Texas", "yucatan": "Yucatán",
              "california": "California", "banda": "the Banda Oriental", "paraguay": "Paraguay", "louisiana": "Louisiana"}

def region_groups():
    regs, pg = F["colonial_regions"](), F["province_groups"]()
    out = {}
    for r, v in regs.items():
        best = max(GROUP_ORDER, key=lambda g: len(set(v["provinces"]) & set(pg[g])))
        if 2 * len(set(v["provinces"]) & set(pg[best])) > len(v["provinces"]):
            out.setdefault(best, []).append(r.removeprefix("colonial_"))
    return out

def saved_tags():
    out = {}
    for line in read(F["TAG_FILE"]).splitlines():
        if line.strip() and not line.startswith("#") and in_mod(line.split()[0]):
            k, t = line.split()
            out[k] = t
    return out

def all_blocs():
    rg, saved = region_groups(), saved_tags()
    out = {}
    for g in GROUPS:
        bl = list(BLOCS.get(g, []))
        named = {r for _, rs, _ in bl for r in rs}
        for r in rg.get(g, []):
            if r not in named:
                bl.append((r, [r], []))
        full = []
        for key, rs, pref in bl:
            # fall back to the regional nation of the union's culture family
            fam_tags = [(fam, saved[f"region:colonial_{rs[0]}:{fam}"]) for fam in FAMILIES if f"region:colonial_{rs[0]}:{fam}" in saved]
            full.append((key, rs, pref, fam_tags))
        out[g] = full
    return out

def bloc_cond(rs):
    return "OR = { " + " ".join(f"colonial_region = colonial_{r}" for r in rs) + " }"

def nat_triggers():
    return f"""# generated by tools/gen_confederations.py: don't edit, run it again
# ROOT: a union. Where its tension stands.
dc_nat_tense = {{ check_variable = {{ which = dc_tension value = 30 }} }}
dc_nat_breaking = {{ check_variable = {{ which = dc_tension value = 85 }} }}
"""

def nat_effects():
    out = ["# generated by tools/gen_confederations.py: don't edit, run it again\n"]
    sets = "".join(f"\tif = {{ limit = {{ has_country_flag = dc_conf_g_{g} }} set_country_flag = dc_nat_g_{g} }}\n" for g in GROUPS)
    out.append(f"""# a union begins its life (ROOT: the union)
dc_nat_begin = {{
	set_country_flag = dc_nat_union
{sets}	if = {{
		limit = {{ NOT = {{ check_variable = {{ which = dc_tension value = 1 }} }} }}
		set_variable = {{ which = dc_tension value = 20 }}
	}}
	if = {{
		# a lone nation has no states to bring in: its constitution settles at once
		limit = {{ has_country_flag = dc_nat_single has_country_flag = dc_conf_central }}
		country_event = {{ id = {NS}.60 days = 365 }}
	}}
	hidden_effect = {{ log = "DCN a union begins its life" }}
}}
""")
    # secession: one bloc, the first that fits
    blocs = all_blocs()
    body = []
    for g in GROUPS:
        ifs = []
        for key, rs, pref, fam_tags in blocs[g]:
            cond = bloc_cond(rs)
            cands = [(None, t) for t in pref] + fam_tags
            if not cands:
                continue
            inner = []
            for fam, t in cands:
                lim = (leaver_test(fam) + " " if fam else "") + f"NOT = {{ exists = {t} }}"
                inner.append(f"""				{'if' if not inner else 'else_if'} = {{
					limit = {{ {lim} }}
					every_owned_province = {{
						limit = {{ {cond} is_capital = no }}
						add_core = {t}
						set_province_flag = dc_nat_seceded
					}}
					release = {t}
					{t} = {{ set_country_flag = dc_nat_fresh{" set_country_flag = changed_from_colonial_nation" if fam in OWN_NAMES else ""} }}
					if = {{
						limit = {{ NOT = {{ has_country_flag = dc_nat_peaceful }} }}
						{t} = {{ set_country_flag = dc_nat_fights }}
					}}
					hidden_effect = {{ log = "DCN {key} secedes as {t}" }}
				}}
""")
            ifs.append(f"""		{'if' if not ifs else 'else_if'} = {{
			limit = {{
				NOT = {{ capital_scope = {{ {cond} }} }}
				num_of_owned_provinces_with = {{ value = 2 {cond} is_capital = no }}
			}}
{''.join(inner)}		}}
""")
        if ifs:
            body.append(f"""	{'if' if not body else 'else_if'} = {{
		limit = {{ has_country_flag = dc_nat_g_{g} }}
{''.join(ifs)}	}}
""")
    out.append(f"""# a bloc of states secedes (ROOT: the union). With the flag dc_nat_peaceful
# it is let go; otherwise the union fights to keep it.
dc_nat_secede = {{
	set_country_flag = dc_nat_seceding
{ind(packed("dc_nat_secede", lambda: "".join(body)), 1)}	# once, here, and not inside the list above: EU4 copies an effect wherever it is
	# called, and 1,500 copies of this one took 20 GB of memory
	every_country = {{
		limit = {{ has_country_flag = dc_nat_fresh }}
		dc_nat_seceder_setup = yes
		clr_country_flag = dc_nat_fresh
	}}
	clr_country_flag = dc_nat_peaceful
}}
# the new state (ROOT: it; PREV: the union)
dc_nat_seceder_setup = {{
	set_country_flag = dc_nat_seceder
	set_country_flag = dc_regional_nation
	change_primary_culture = PREV
	dc_set_new_world_primary_culture = yes
	every_owned_province = {{ limit = {{ NOT = {{ culture = afro_american }} }} change_culture = PREV }}
	dc_slav_secede = yes
	add_country_modifier = {{ name = dc_nat_secession duration = 3650 }}
	capital_scope = {{ build_to_forcelimit = {{ infantry = 0.7 cavalry = 0.2 artillery = 0.1 }} }}
	add_yearly_manpower = 2
	add_treasury = 200
	set_variable = {{ which = dc_central value = 1 }}
	set_variable = {{ which = dc_tension value = 20 }}
	set_country_flag = dc_nat_new
}}
# a lone nation calls its own constituent congress (ROOT: it)
dc_nat_found_single = {{
	set_country_flag = dc_conf_central
	set_country_flag = dc_conf_stage_confederation
	set_country_flag = dc_nat_single
	set_variable = {{ which = dc_unity value = 60 }}
	set_variable = {{ which = dc_central value = 0 }}
{''.join(f"	if = {{ limit = {{ capital_scope = {{ {in_group(g)} }} }} set_country_flag = dc_conf_g_{g} }}{chr(10)}" for g in GROUPS)}	dc_conf_clear_choices = yes
	set_country_flag = dc_conf_convening
	country_event = {{ id = {NS}.10 }}
	hidden_effect = {{ log = "DCN constituent congress of a single nation" }}
}}
""")
    return "".join(out)

def nat_decisions(loc):
    out = ["# generated by tools/gen_confederations.py: don't edit, run it again\ncountry_decisions = {\n\n"]
    out.append(f"""	dc_nat_compromise = {{
		potential = {{
			has_country_flag = dc_nat_union
			dc_nat_tense = yes
		}}
		allow = {{
			is_at_war = no
			adm_power = 100
			dip_power = 50
			NOT = {{ has_country_modifier = dc_nat_compromise }}
		}}
		effect = {{
			add_adm_power = -100
			add_dip_power = -50
			subtract_variable = {{ which = dc_tension value = 15 }}
			add_country_modifier = {{ name = dc_nat_compromise duration = 3650 }}
			hidden_effect = {{ log = "DCN a great compromise" }}
		}}
		ai_will_do = {{
			factor = 1
			modifier = {{ factor = 0 NOT = {{ check_variable = {{ which = dc_tension value = 55 }} }} }}
		}}
	}}

	dc_nat_devolve = {{
		potential = {{
			has_country_flag = dc_nat_union
			NOT = {{ has_country_flag = dc_conf_central }}
			check_variable = {{ which = dc_central value = 3 }}
		}}
		allow = {{
			is_at_war = no
			adm_power = 75
		}}
		effect = {{
			add_adm_power = -75
			subtract_variable = {{ which = dc_central value = 1 }}
			subtract_variable = {{ which = dc_tension value = 5 }}
			hidden_effect = {{ log = "DCN devolves power" }}
		}}
		ai_will_do = {{
			factor = 1
			modifier = {{ factor = 0 NOT = {{ check_variable = {{ which = dc_tension value = 50 }} }} }}
			modifier = {{ factor = 0 NOT = {{ check_variable = {{ which = dc_central value = 5 }} }} }}
			modifier = {{ factor = 0.3 dc_conf_iberian = yes }}
		}}
	}}

	dc_nat_strengthen = {{
		potential = {{
			has_country_flag = dc_nat_union
			NOT = {{ has_country_flag = dc_conf_central }}
			NOT = {{ check_variable = {{ which = dc_central value = 4 }} }}
		}}
		allow = {{
			is_at_war = no
			adm_power = 75
		}}
		effect = {{
			add_adm_power = -75
			change_variable = {{ which = dc_central value = 1 }}
			change_variable = {{ which = dc_tension value = 3 }}
			hidden_effect = {{ log = "DCN strengthens the government" }}
		}}
		ai_will_do = {{
			factor = 1
			modifier = {{ factor = 0 check_variable = {{ which = dc_central value = 2 }} }}
		}}
	}}

	dc_nat_constitution = {{
		major = yes
		potential = {{
			is_subject = no
			OR = {{
				has_country_flag = dc_regional_nation
				has_country_flag = changed_from_colonial_nation
				is_former_colonial_nation = yes
			}}
			capital_scope = {{ dc_in_colonial_region = yes }}
			NOT = {{ has_country_flag = dc_nat_union }}
			NOT = {{ has_country_flag = dc_conf_central }}
			NOT = {{ has_country_flag = dc_conf_member }}
			NOT = {{ has_country_flag = dc_nat_seceder }}
		}}
		allow = {{
			is_at_war = no
			adm_power = 50
		}}
		effect = {{
			add_adm_power = -50
			dc_nat_found_single = yes
		}}
		ai_will_do = {{
			factor = 1
			modifier = {{ factor = 0 NOT = {{ is_year = 1700 }} }}
			# where a union with the neighbours is likely, leave them ten years to call a congress first (gen_fates.py)
			modifier = {{
				factor = 0
				dc_fate_home = yes
				OR = {{
					AND = {{ has_country_flag = dc_regional_nation NOT = {{ had_country_flag = {{ flag = dc_regional_nation days = 3650 }} }} }}
					AND = {{ has_country_flag = dc_rev_nation NOT = {{ had_country_flag = {{ flag = dc_rev_nation days = 3650 }} }} }}
				}}
			}}
		}}
	}}
}}
""")
    loc += [("dc_nat_compromise_title", "Seek a Great Compromise"),
            ("dc_nat_compromise_desc", "Sectional tension threatens the union. Our statesmen can broker a compromise: a balance of new states, a tariff both sides can live with, a promise to each section that the other will not rule it."),
            ("dc_nat_devolve_title", "Return Powers to the States"),
            ("dc_nat_devolve_desc", "The national government has gathered too much into its hands. Returning some of its powers to the states will ease the tension, at the cost of the government's reach."),
            ("dc_nat_strengthen_title", "Strengthen the National Government"),
            ("dc_nat_strengthen_desc", "The states ignore the national government at will. A stronger government can hold them together, though some will resent it."),
            ("dc_nat_constitution_title", "Convene a Constituent Congress"),
            ("dc_nat_constitution_desc", "We are independent, but we have no settled constitution. A constituent congress must decide who governs, how much power the capital holds, and what rights the provinces keep.")]
    return "".join(out)

def nat_event(eid, desc, body, picture="DIPLOMACY_eventPicture", hidden=False, extra=""):
    head = f"country_event = {{\n\tid = {NN}.{eid}\n"
    if hidden:
        head += "\thidden = yes\n"
    else:
        head += f"\ttitle = {NN}.{eid}.t\n" + (desc if desc.startswith("\tdesc") else f"\tdesc = {desc}\n") + f"\tpicture = {picture}\n"
    return head + extra + ind(body, 1) + "}\n\n"

def nlog(msg):
    return f'hidden_effect = {{ log = "DCN {msg}" }}\n'

def variants(eid, items):
    """items: [(trigger, suffix, text)] -> desc block and loc; the last has no trigger"""
    keys = [(t, f"{NN}.{eid}.d{'_' + s if s else ''}") for t, s, _ in items]
    loc = [(f"{NN}.{eid}.d{'_' + s if s else ''}", x) for _, s, x in items]
    return desc_variants(eid, keys), loc

def nat_events(loc):
    E = [f"namespace = {NN}\n\n# generated by tools/gen_confederations.py: don't edit, run it again\n"
         "# dc_tension (0-100) and dc_central (<=1 loose, 2-4 balanced, >=5 centralised) live on the union.\n\n"]
    L = loc.append
    tick = "is_triggered_only = yes\n"
    # after the confederation's own pulse (dc_conf.30) is done with it
    union = "trigger = { has_country_flag = dc_nat_union NOT = { has_country_flag = dc_conf_central } }\n"
    clamp = """if = { limit = { check_variable = { which = dc_tension value = 101 } } set_variable = { which = dc_tension value = 100 } }
if = { limit = { NOT = { check_variable = { which = dc_tension value = 0 } } } set_variable = { which = dc_tension value = 0 } }
"""

    # 1: yearly
    E.append(nat_event(1, "", tick + union + f"""immediate = {{
	change_variable = {{ which = dc_tension value = 1 }}
	if = {{ limit = {{ check_variable = {{ which = dc_central value = 5 }} }} change_variable = {{ which = dc_tension value = 3 }} }}
	else_if = {{ limit = {{ NOT = {{ check_variable = {{ which = dc_central value = 2 }} }} }} change_variable = {{ which = dc_tension value = 2 }} }}
	else = {{ subtract_variable = {{ which = dc_tension value = 2 }} }}
	if = {{ limit = {{ has_country_modifier = dc_conf_stable_union }} subtract_variable = {{ which = dc_tension value = 1 }} }}
	if = {{ limit = {{ has_country_modifier = dc_nat_compromise }} subtract_variable = {{ which = dc_tension value = 1 }} }}
	if = {{ limit = {{ has_country_modifier = dc_fate_settled }} subtract_variable = {{ which = dc_tension value = 3 }} }}	# gen_fates.py
	if = {{ limit = {{ dc_conf_british = yes }} subtract_variable = {{ which = dc_tension value = 1 }} }}
	if = {{
		# Spanish America: the pendulum swings hard between federation and centralism
		limit = {{ dc_conf_iberian = yes }}
		random_list = {{
			50 = {{ change_variable = {{ which = dc_tension value = 3 }} }}
			50 = {{ subtract_variable = {{ which = dc_tension value = 1 }} }}
		}}
	}}
	if = {{ limit = {{ dc_conf_autocratic = yes }} change_variable = {{ which = dc_tension value = 1 }} }}
{ind(clamp, 1)}	if = {{
		# fallback: seceders still waiting for their war and constitution
		limit = {{ any_country = {{ has_country_flag = dc_nat_new is_neighbor_of = ROOT }} }}
		country_event = {{ id = {NN}.3 }}
	}}
	if = {{
		limit = {{
			dc_nat_breaking = yes
			is_at_war = no
			NOT = {{ has_country_flag = dc_nat_civil_war }}
		}}
		# over slavery: gen_secession.py. Otherwise a bloc of regions leaves
		if = {{ limit = {{ dc_sec_ready = yes }} country_event = {{ id = dc_sec.3 }} }}
		else = {{ country_event = {{ id = {NN}.30 }} }}
	}}
	else_if = {{
		limit = {{ dc_nat_tense = yes }}
		random_list = {{
			12 = {{ country_event = {{ id = {NN}.10 }} }}
			10 = {{
				modifier = {{ factor = 0 NOT = {{ num_of_cities = 12 }} }}
				modifier = {{ factor = 0 has_country_flag = dc_slav_begun }}
				country_event = {{ id = {NN}.11 }}
			}}
			10 = {{
				modifier = {{ factor = 0 NOT = {{ check_variable = {{ which = dc_central value = 5 }} }} }}
				country_event = {{ id = {NN}.12 }}
			}}
			10 = {{
				modifier = {{ factor = 0 check_variable = {{ which = dc_central value = 2 }} }}
				country_event = {{ id = {NN}.13 }}
			}}
			15 = {{
				modifier = {{ factor = 0 NOT = {{ dc_conf_iberian = yes }} }}
				country_event = {{ id = {NN}.20 }}
			}}
			60 = {{ }}
		}}
	}}
	{nlog("pulse tension checked").strip()}
}}
option = {{ name = {NN}.1.a }}
""", hidden=True))

    def crisis(eid, title, items, opts, picture, extra_trig=""):
        d, l = variants(eid, items)
        o = "".join(option(f"{NN}.{eid}.{k}", eff + nlog(f"crisis {eid} answered {k}"), ai(*w)) for k, eff, w, _ in opts)
        E.append(nat_event(eid, d, tick + f"trigger = {{ has_country_flag = dc_nat_union {extra_trig}}}\n" + o, picture=picture))
        L((f"{NN}.{eid}.t", title)); loc.extend(l)
        for k, _, _, text in opts:
            L((f"{NN}.{eid}.{k}", text))

    hist_us = "has_country_flag = dc_nat_g_american_territory dc_conf_british = yes"
    crisis(10, "The Tariff Question", [
        (hist_us, "us", "A tariff to protect the manufactures of the north has passed Congress. The planters of the south, who sell their cotton abroad and buy their goods there, call it the Tariff of Abominations, and South Carolina's convention declares it null and void within the state."),
        ("dc_conf_iberian = yes", "iberian", "The capital's merchants want the customs revenue of every port; the provinces want their own customs houses and their own trade. A province has closed its ports to the capital's goods."),
        ("", "", "The national tariff divides the union: the manufacturing provinces want protection, the exporting provinces free trade. One state legislature has declared the tariff void within its borders.")],
        [("a", "subtract_variable = { which = dc_tension value = 8 }\nadd_years_of_income = -0.1\n", (10, [(2, "dc_conf_british = yes")]), "A compromise tariff, lowered over ten years."),
         ("b", "change_variable = { which = dc_central value = 1 }\nchange_variable = { which = dc_tension value = 6 }\nadd_prestige = 5\n", (8, [(2, "dc_conf_iberian = yes"), (2, "dc_conf_autocratic = yes")]), "The law will be enforced, by force if need be."),
         ("c", "subtract_variable = { which = dc_central value = 1 }\nsubtract_variable = { which = dc_tension value = 3 }\nadd_stability = -1\n", (4, [(0.5, "dc_conf_iberian = yes")]), "Let each state decide which laws it will obey.")],
        "MERCHANTS_TALKING_eventPicture")
    crisis(11, "New States for the Union", [
        (hist_us, "us", "Settlers have filled the western territories, and they ask to be admitted as states. Will they be free states or slave states? Every new pair of senators tips the balance between north and south, and Congress is deadlocked."),
        ("dc_conf_iberian = yes", "iberian", "The frontier territories ask to be made provinces with their own governments. The capital would rather rule them through its own governors and garrisons."),
        ("", "", "Our frontier lands ask to join the union as states of their own. Whose law will rule them, and on whose side of the union's quarrels will they stand?")],
        [("a", "subtract_variable = { which = dc_tension value = 10 }\nadd_prestige = -5\n", (10, [(2, "dc_conf_british = yes")]), "A compromise: admit them in pairs, one for each side."),
         ("b", "change_variable = { which = dc_central value = 1 }\nchange_variable = { which = dc_tension value = 8 }\n", (6, [(2, "dc_conf_iberian = yes")]), "Congress decides, and the territories obey."),
         ("c", "subtract_variable = { which = dc_central value = 1 }\nchange_variable = { which = dc_tension value = 5 }\n", (6, [(1.5, "dc_conf_british = yes")]), "Let the settlers decide for themselves.")],
        "COLONIZATION_eventPicture")
    crisis(12, "Federal Tyranny?", [
        ("dc_conf_iberian = yes", "iberian", "The governors sent from the capital rule the provinces like conquered lands, and the provincial notables talk openly of a pronunciamiento."),
        ("", "", "The national government taxes, conscripts and judges as it pleases, and the states' governors complain that they are mere clerks of the capital. Pamphlets compare the government to the tyrants the nation once overthrew.")],
        [("a", "subtract_variable = { which = dc_central value = 2 }\nsubtract_variable = { which = dc_tension value = 10 }\nadd_prestige = -10\n", (10, [(3, "dc_conf_british = yes"), (0.3, "dc_conf_iberian = yes")]), "Restore the states' rights."),
         ("b", "change_variable = { which = dc_tension value = 10 }\nadd_stability = 1\nadd_country_modifier = { name = dc_nat_crackdown duration = 1825 }\n", (8, [(3, "dc_conf_iberian = yes"), (3, "dc_conf_autocratic = yes")]), "Order before liberty."),
         ("c", "change_variable = { which = dc_tension value = 4 }\n", (5, []), "Ignore the pamphleteers.")],
        "ANGRY_MOB_eventPicture")
    crisis(13, "The States Defy the Union", [
        ("", "", "The national government's laws go unenforced and its taxes uncollected. The states coin their own money, keep their own armies and make their own treaties with foreign powers.")],
        [("a", "change_variable = { which = dc_central value = 2 }\nchange_variable = { which = dc_tension value = 5 }\n", (10, [(2, "dc_conf_iberian = yes")]), "Enforce the national law."),
         ("b", "subtract_variable = { which = dc_tension value = 3 }\nadd_country_modifier = { name = dc_conf_paralysis duration = 730 }\n", (8, [(2, "dc_conf_british = yes")]), "The union rests on consent, not force.")],
        "COURT_eventPicture")
    # 20: federalists against centralists (Spanish America)
    crisis(20, "Federalists and Centralists", [
        ("has_country_flag = dc_nat_g_mexican_territory check_variable = { which = dc_central value = 4 }", "mx_central", "Santa Anna has abolished the federal constitution and its free states. The Siete Leyes make them departments ruled from Mexico City, and Texas, Yucatán and Zacatecas have risen in the name of the constitution of 1824."),
        ("has_country_flag = dc_nat_g_mexican_territory", "mx_federal", "The federal republic of 1824 gives the states their own militias and revenues, and the government in Mexico City cannot pay its army. The generals and the clergy issue the Plan of Cuernavaca against the federalists."),
        ("has_country_flag = dc_nat_g_plata check_variable = { which = dc_central value = 4 }", "pl_central", "The Unitarians of Buenos Aires rule the provinces as if they were the port's estates. The caudillos of the littoral and the interior call their gauchos to arms for the federal cause."),
        ("has_country_flag = dc_nat_g_plata", "pl_federal", "The provinces are sovereign, the confederation a name. Buenos Aires keeps the customs revenue for itself, and the Unitarians in exile plot to give the nation one government at last."),
        ("check_variable = { which = dc_central value = 4 }", "central", "The centralists rule from the capital, and the provinces' federalists pronounce against them, demanding their old constitution back."),
        ("", "", "The federalists rule, and the capital is powerless. The army and the centralists pronounce against them, promising order.")],
        [("a", "if = { limit = { check_variable = { which = dc_central value = 4 } } subtract_variable = { which = dc_central value = 3 } }\nelse = { change_variable = { which = dc_central value = 3 } }\nsubtract_variable = { which = dc_tension value = 8 }\nadd_stability = -1\n",
          (10, [(1.5, "dc_conf_spanish = yes")]), "Give way: a new constitution for a new government."),
         ("b", "change_variable = { which = dc_tension value = 8 }\nrandom_list = { 70 = { } 30 = { set_country_flag = dc_nat_peaceful dc_nat_secede = yes country_event = { id = dc_nat.3 days = 7 } } }\n",
          (8, [(1.5, "dc_conf_autocratic = yes")]), "Crush the pronunciamiento.")],
        "REVOLUTION_eventPicture", extra_trig="dc_conf_iberian = yes ")

    # 2: the civil war, checked while it lasts: taking the rebel capital ends it
    # (on a trigger: an event that triggers itself again keeps the whole chain in memory)
    E.append(nat_event(2, "", """trigger = {
	has_country_flag = dc_nat_civil_war
	had_country_flag = { flag = dc_nat_civil_war days = 30 }
	OR = {
		NOT = { any_country = { has_country_flag = dc_nat_seceder war_with = ROOT } }
		any_country = { has_country_flag = dc_nat_seceder war_with = ROOT capital_scope = { controlled_by = ROOT } }
	}
}
mean_time_to_happen = { days = 10 }
""" + f"""immediate = {{
	every_country = {{
		limit = {{
			has_country_flag = dc_nat_seceder
			war_with = ROOT
			capital_scope = {{ controlled_by = ROOT }}
		}}
		ROOT = {{ inherit = PREV }}
		ROOT = {{ set_country_flag = dc_nat_won }}
	}}
	if = {{
		limit = {{ NOT = {{ any_country = {{ has_country_flag = dc_nat_seceder war_with = ROOT }} }} }}
		country_event = {{ id = {NN}.40 }}
	}}
	{nlog("civil war checked").strip()}
}}
option = {{ name = {NN}.1.a }}
""", hidden=True))

    # 3: the day after secession (ROOT: the union)
    E.append(nat_event(3, "", tick + f"""immediate = {{
	every_country = {{
		# Dixie and the Free States (gen_secession.py) may lie apart from what is left
		limit = {{ has_country_flag = dc_nat_new OR = {{ is_neighbor_of = ROOT has_country_flag = dc_sec_dixie has_country_flag = dc_sec_free_nation }} }}
		clr_country_flag = dc_nat_new
		country_event = {{ id = {NN}.35 }}
		if = {{
			limit = {{ has_country_flag = dc_nat_fights }}
			# the seceders fire the first shot, as at Fort Sumter
			declare_war = ROOT
			ROOT = {{
				set_country_flag = dc_nat_civil_war
			}}
			{nlog("the war between the states begins").strip()}
		}}
	}}
}}
option = {{ name = {NN}.1.a }}
""", hidden=True))

    # 30: the house divided
    d, l = variants(30, [
        ("has_country_flag = dc_nat_g_american_territory dc_conf_british = yes", "us", "A house divided against itself cannot stand. The southern states, sure that the federal government means to strike at slavery, hold conventions and vote to leave the union. In Washington the president must decide whether the union can be dissolved at will."),
        ("check_variable = { which = dc_central value = 5 }", "central", "The states will no longer be ruled from the capital. Their legislatures have voted to secede and are raising armies of their own."),
        ("NOT = { check_variable = { which = dc_central value = 2 } }", "loose", "The union has become a name. A bloc of states has decided that it gains nothing from it, and has voted to go its own way."),
        ("", "", "Years of quarrels have come to a head. A bloc of states has voted to leave the union.")])
    E.append(nat_event(30, d, tick + union + option(f"{NN}.30.a", "dc_nat_secede = yes\ncountry_event = { id = dc_nat.3 days = 7 }\nset_variable = { which = dc_tension value = 50 }\nadd_country_modifier = { name = dc_nat_civil_war duration = 1825 }\n" + nlog("the union fights to keep its states"),
                   ai(10, [(2, "dc_conf_british = yes"), (2, "dc_conf_iberian = yes"), (2, "dc_conf_autocratic = yes")]))
        + option(f"{NN}.30.b", "trigger = { NOT = { has_country_flag = dc_nat_last_compromise } }\nset_country_flag = dc_nat_last_compromise\nsubtract_variable = { which = dc_tension value = 25 }\nadd_prestige = -20\nadd_stability = -1\n" + nlog("one last compromise"),
                   ai(10, [(2, "dc_conf_british = yes")]))
        + option(f"{NN}.30.c", "set_country_flag = dc_nat_peaceful\ndc_nat_secede = yes\ncountry_event = { id = dc_nat.3 days = 7 }\nset_variable = { which = dc_tension value = 20 }\nadd_prestige = -50\n" + nlog("the union lets them go"),
                   ai(3, [(0.3, "dc_conf_iberian = yes")])),
        picture="CIVIL_WAR_eventPicture"))
    L((f"{NN}.30.t", "The House Divided")); loc.extend(l)
    L((f"{NN}.30.a", "The union is perpetual. To arms!"))
    L((f"{NN}.30.b", "One last compromise."))
    L((f"{NN}.30.c", "Let the erring sisters go in peace."))

    # 35: the seceders write their own constitution (ROOT: the new state, FROM: the old union)
    sets = lambda ex, c: f"dc_conf_clear_choices = yes\nset_country_flag = dc_conf_exec_{ex}\nset_variable = {{ which = dc_central value = {c} }}\n" + \
        "".join(f"if = {{ limit = {{ capital_scope = {{ {in_group(g)} }} }} set_country_flag = dc_conf_g_{g} }}\n" for g in ("southern", "plata")) + \
        "dc_conf_apply_constitution = yes\ndc_nat_begin = yes\n"
    d, l = variants(35, [
        ("has_country_flag = dc_sec_free_nation", "free", "The delegates meet in the hall where the first declaration was signed, and need only a morning for the first article: neither slavery nor involuntary servitude shall exist in the Free States. The rest, who shall govern and how, takes longer."),
        ("OR = { has_country_flag = dc_sec_dixie AND = { dc_conf_fam_en = yes capital_scope = { " + in_group("southern") + " } } }", "south", R["southern"]["compromise"] + " Its preamble speaks of each state acting in its sovereign and independent character."),
        ("", "", "Our convention meets to give the new nation a constitution. We left the union to be free of its government; what kind of government will we have instead?")])
    E.append(nat_event(35, d, tick + "trigger = { has_country_flag = dc_nat_seceder }\n"
        + option(f"{NN}.35.a", sets("presidential", 1) + nlog("seceders choose a president and states' rights"), ai(10, [(3, "dc_conf_british = yes")]))
        + option(f"{NN}.35.b", sets("autocrat", 5) + "set_country_flag = dc_conf_autocrat\n" + nlog("seceders choose a dictator"), ai(5, [(3, "dc_conf_iberian = yes"), (3, "dc_conf_autocratic = yes")]))
        + option(f"{NN}.35.c", sets("monarchy", 2) + nlog("seceders choose a crown"), ai(3, [(3, "dc_conf_fam_pt = yes")])),
        picture="BIG_BOOK_eventPicture"))
    L((f"{NN}.35.t", "A Constitution of Our Own")); loc.extend(l)
    L((f"{NN}.35.a", "A president and sovereign states."))
    L((f"{NN}.35.b", "A dictator for the duration of the war."))
    L((f"{NN}.35.c", "A crown, above the quarrels of the states."))

    # 40: the civil war is over (ROOT: the union)
    E.append(nat_event(40, desc_variants(40, [("has_country_flag = dc_nat_won", f"{NN}.40.d_won"), ("", f"{NN}.40.d_lost")]),
        tick + union + "immediate = { clr_country_flag = dc_nat_civil_war }\n"
        + option(f"{NN}.40.a", "trigger = { has_country_flag = dc_nat_won }\nclr_country_flag = dc_nat_won\nset_variable = { which = dc_tension value = 30 }\nchange_variable = { which = dc_central value = 1 }\nadd_prestige = 25\nremove_country_modifier = dc_nat_civil_war\n" + nlog("the union is preserved") + "hidden_effect = {\n\tif = { limit = { has_country_flag = dc_sec_war_north } country_event = { id = dc_sec.43 days = 15 } }\n\telse = { country_event = { id = dc_slav.21 days = 30 } }\n\tif = { limit = { has_country_flag = dc_sec_war_south } country_event = { id = dc_sec.42 days = 60 } }\n}\n", "")
        + option(f"{NN}.40.b", "trigger = { NOT = { has_country_flag = dc_nat_won } }\nset_variable = { which = dc_tension value = 15 }\nadd_prestige = -25\nremove_country_modifier = dc_nat_civil_war\nevery_country = { limit = { has_country_flag = dc_nat_seceder is_neighbor_of = ROOT } clr_country_flag = dc_nat_seceder clr_country_flag = dc_nat_fights }\n" + nlog("the seceders are recognised") + "hidden_effect = { if = { limit = { OR = { has_country_flag = dc_sec_war_south has_country_flag = dc_sec_war_north } } country_event = { id = dc_sec.41 days = 15 } } }\n", ""),
        picture="CIVIL_WAR_eventPicture"))
    L((f"{NN}.40.t", "The War Between the States Ends"))
    L((f"{NN}.40.d_won", "The rebellion is over. The seceded states are back in the union, their armies disbanded and their leaders in prison or in exile. Now comes the harder work of reconstruction, and of deciding what the war has changed."))
    L((f"{NN}.40.d_lost", "We could not bring the seceded states back by force. They stand apart now as a nation of their own, and we must learn to live beside them."))
    L((f"{NN}.40.a", "The union is preserved."))
    L((f"{NN}.40.b", "We recognise their independence."))

    # 50-54: California and Alaska
    def flav(eid, title, text, trig, mtth, opts, picture):
        o = "".join(option(f"{NN}.{eid}.{k}", eff, "") for k, eff, _ in opts)
        E.append(nat_event(eid, f"{NN}.{eid}.d", f"fire_only_once = yes\ntrigger = {{\n{ind(trig, 1)}}}\nmean_time_to_happen = {{ months = {mtth} }}\n" + o, picture=picture))
        L((f"{NN}.{eid}.t", title)); L((f"{NN}.{eid}.d", text))
        for k, _, t in opts:
            L((f"{NN}.{eid}.{k}", t))
    cal = "num_of_owned_provinces_with = { value = 2 colonial_region = colonial_california }\n"
    flav(50, "Gold in California", "A carpenter building a sawmill on the American River has found flakes of gold in the tailrace. Within months the news has crossed the oceans, and ships full of fortune-seekers are sailing for San Francisco.",
         cal + "is_year = 1820\nNOT = { has_global_flag = dc_nat_gold_rush }\n", 240,
         [("a", "set_global_flag = dc_nat_gold_rush\nrandom_owned_province = { limit = { colonial_region = colonial_california } change_trade_goods = gold add_base_production = 2 add_base_manpower = 2 }\nevery_owned_province = { limit = { colonial_region = colonial_california } add_base_tax = 1 }\nadd_treasury = 100\n" + nlog("gold rush"), "The rush is on!")],
         "TRADE_GOODS_METALS_AND_MINING_EQUIPENT_eventPicture")
    flav(51, "The Ranchos of California", "The government has granted the old mission lands to the Californio families. Vast ranchos of cattle now stretch from San Diego to Sonoma, and the dons ride out to their rodeos in silver-trimmed saddles.",
         cal + "is_year = 1770\nOR = { dc_conf_iberian = yes primary_culture = californio }\n", 300,
         [("a", "every_owned_province = { limit = { colonial_region = colonial_california } add_base_production = 1 }\nadd_stability = 1\n" + nlog("ranchos"), "Let the dons have their ranchos.")],
         "COLONIZATION_eventPicture")
    flav(52, "A Russian Fort on the Coast", "Russian fur traders of the Russian-American Company have built a stockaded fort on the coast north of us, with a settlement of Aleut hunters and a farm meant to feed Alaska.",
         cal + "is_year = 1790\nany_country = { dc_conf_fam_ru = yes num_of_owned_provinces_with = { value = 1 colonial_region = colonial_alaska } }\n", 300,
         [("a", "add_dip_power = 25\nadd_treasury = 50\n", "Trade with them."), ("b", "add_prestige = 5\nadd_mil_power = 25\n", "Warn them off our coast.")],
         "TRADE_GOODS_FURS_FISH_AND_SALT_eventPicture")
    flav(53, "Sell Alaska?", "Our Alaskan colonies cost more to defend than their furs are worth, and a rival could take them from us whenever it pleased. A neighbour in the New World has offered to buy them for a handsome sum.",
         "num_of_owned_provinces_with = { value = 2 colonial_region = colonial_alaska }\nNOT = { capital_scope = { continent = north_america } }\nis_year = 1840\nany_country = { has_country_flag = dc_nat_union capital_scope = { continent = north_america } is_neighbor_of = ROOT }\n", 240,
         [("a", "random_country = { limit = { has_country_flag = dc_nat_union capital_scope = { continent = north_america } is_neighbor_of = ROOT } save_event_target_as = dc_nat_buyer }\nevery_owned_province = { limit = { colonial_region = colonial_alaska } cede_province = event_target:dc_nat_buyer }\nadd_treasury = 500\n" + nlog("alaska sold"), "Sell it, and be rid of it."),
          ("b", "add_prestige = 10\n", "Our flag stays.")],
         "TRADE_GOODS_FURS_FISH_AND_SALT_eventPicture")

    # the court in the new world moved to gen_revolutions.py (dc_rev.39-45), for every crown
    L((f"{NN}.1.a", "OK"))
    return "".join(E)

def nat_modifiers():
    M = {
        "dc_nat_secession": {"land_morale": 0.15, "manpower_recovery_speed": 0.25, "global_unrest": -2},
        "dc_nat_civil_war": {"manpower_recovery_speed": 0.2, "war_exhaustion": 0.02, "global_unrest": 2},
        "dc_nat_compromise": {"global_unrest": -1, "stability_cost_modifier": -0.1},
        "dc_nat_crackdown": {"global_unrest": -2, "republican_tradition": -0.2},
    }
    names = {"dc_nat_secession": "The Cause of Independence", "dc_nat_civil_war": "Civil War", "dc_nat_compromise": "A Great Compromise",
             "dc_nat_crackdown": "Martial Law"}
    out = "# generated by tools/gen_confederations.py: don't edit, run it again\n\n"
    for k, v in M.items():
        out += f"{k} = {{\n" + "".join(f"\t{a} = {b}\n" for a, b in v.items()) + "}\n\n"
    return out, list(names.items())

def loc_file(lang, pairs):
    return f"l_{lang}:\n" + "".join(f' {k}:0 "{v}"\n' for k, v in pairs)

def main():
    T = tags()
    if PACK:
        scripted_effects(T); nat_effects()
        fams = "OR = {\n" + "".join(f"\tdc_conf_fam_{f} = yes\n" for f in ACTIVE) + "}\n"
        files = slot_files("conf", {"dc_is": fams})
        F["write_pack"] = files
        prev = set(open(main_list(OUTPUT_LIST), encoding="utf-8").read().split())
        for rel, text in files.items():
            assert rel in prev, rel
            with open(os.path.join(MOD, rel), "w", encoding="cp1252", newline="\n") as f:
                f.write(text)
        print(f"{len(files)} files for the pack {PACK}, {len(T)} group tags")
        return
    files = {}
    loc = []
    files["common/scripted_triggers/dc_confederation.txt"] = scripted_triggers(T)
    # EU4 crashes on load if a log line in a scripted effect has a [..] name
    # placeholder (events are fine), so leave them out there
    files["common/scripted_effects/dc_confederation.txt"] = re.sub(
        r'(log = "[^"]*)"', lambda m: re.sub(r" ?\[[^\]]*\]", "", m.group(1)) + '"', scripted_effects(T))
    files["decisions/dc_confederations.txt"] = decisions(loc)
    files["events/dc_confederation.txt"] = events(loc)
    files["common/subject_types/dc_confederation.txt"] = subject_type()
    mods, mod_loc = modifiers()
    files["common/event_modifiers/dc_confederation.txt"] = mods
    loc += mod_loc
    files["common/opinion_modifiers/dc_confederation.txt"] = opinion_modifiers()
    files["common/on_actions/dc_confederation_on_actions.txt"] = on_actions()
    # the life of a nation (dc_nat)
    nloc = []
    files["common/scripted_triggers/dc_nation_politics.txt"] = nat_triggers()
    files["common/scripted_effects/dc_nation_politics.txt"] = re.sub(
        r'(log = "[^"]*)"', lambda m: re.sub(r" ?\[[^\]]*\]", "", m.group(1)) + '"', nat_effects())
    files["decisions/dc_nation_politics.txt"] = nat_decisions(nloc)
    files["events/dc_nation_politics.txt"] = nat_events(nloc)
    nmods, nmod_loc = nat_modifiers()
    files["common/event_modifiers/dc_nation_politics.txt"] = nmods
    nloc += nmod_loc
    for lang in LANGS:
        files[f"localisation/dc_nation_politics_l_{lang}.yml"] = loc_file(lang, nloc)
    loc += [(SUBJECT, "Confederated State"), (f"{SUBJECT}_title", "Confederated State"), (f"{SUBJECT}_title_plural", "Confederated States"),
            (f"{SUBJECT}_long_desc", "A confederated state keeps its own government but follows the congress of its confederation in war and diplomacy. It cannot be annexed: a constitution, once ratified, brings it into the union."),
            (f"{SUBJECT}_is_our", "$NAME|Y$ is a state of our confederation")]
    for g, adj in zip(GROUPS, ADJS):
        name, cadj = CONGRESS_NAMES.get(g, (f"{adj} Congress", adj))
        loc += [(f"dc_conf_congress_{g}", name), (f"dc_conf_congress_{g}_ADJ", cadj)]
    for lang in LANGS:
        files[f"localisation/dc_confederation_l_{lang}.yml"] = loc_file(lang, loc)

    files.update(slot_files("conf", {"dc_is": ""}))
    # write only files that are new or ours
    prev = set(open(OUTPUT_LIST, encoding="utf-8").read().split()) if os.path.exists(OUTPUT_LIST) else set()
    for rel in files:
        path = os.path.join(MOD, rel)
        if os.path.exists(path) and rel not in prev:
            sys.exit(f"{rel} exists and is not ours: not overwriting it")
    for rel in prev - set(files):
        if os.path.exists(os.path.join(MOD, rel)):
            os.remove(os.path.join(MOD, rel))
    for rel, text in files.items():
        path = os.path.join(MOD, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        bom = rel.endswith(".yml")
        with open(path, "w", encoding="utf-8-sig" if bom else "cp1252", newline="\n") as f:
            f.write(text)
    with open(OUTPUT_LIST, "w", encoding="utf-8") as f:
        f.write("".join(r + "\n" for r in files))
    print(f"{len(files)} files, {len(loc)} localisation keys, {len(T)} group tags")
    if "--test" in sys.argv:
        d = sys.argv[sys.argv.index("--test") + 1]
        print("test:", test_script(os.path.join(d, "conf_test.txt")))

if __name__ == "__main__":
    main()
