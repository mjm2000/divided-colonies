"""Names of the regional formables: one per colonial region and culture.

Each culture has nine lines, in the order of ORDER. A name starting with *
is based on something historical: a colony, a claim, a settlement, or a name
the region really had. + is from the mod "New World Colony Names Fan Fork"
(Steam workshop 2776989437) or from Divided Colonies' own colonial_regions.
= is from the Victoria 2 mod "Divergences of Darkness" (Fan Fork): Qingqiu, the Chinese
of the Pacific coast, Zhourao, the Chinese of Australia, and Hokkaigan, the Japanese of Alaska.
The others are invented, mostly "New" + a home region.
EU4's font only has Western European letters; others are simplified.
"""

ORDER = [
    "acadia newbrunswick newfoundland lowercanada uppercanada ruperts_land greenland",
    "maine newhampshire vermont massachusetts rhodeisland connecticut newyork jersey",
    "pennsylvania delaware maryland virginia northcarolina southcarolina georgia florida",
    "ohio louisiana texas new_mexico california oregon alaska",
    "mexico newgalicia newnavarra newbiscay nuevo_leon nuevo_santander nueva_extremadura yucatan",
    "guatemala chiapas honduras san_salvador nicaragua costa_rica cuba hispaniola",
    "colombia venezuela quito peru upper_peru chile la_plata paraguay uruguay guyana",
    "graopara maranhao pernambuco bahia goyaz matogrosso espirito_santo sao_paulo rio riograndedosul minasgerais",
    "new_south_wales victoria queensland south_australia western_australia northwest_territory tasmania new_zealand",
]

ADJECTIVES = [
    "Acadian|New Brunswicker|Newfoundlander|Lower Canadian|Upper Canadian|Ruperter|Greenlandic",
    "Mainer|New Hampshirite|Vermonter|Bostonian|Rhode Islander|Connecticuter|New Yorker|New Jerseyan",
    "Pennsylvanian|Delawarean|Marylander|Virginian|North Carolinian|Carolinian|Georgian|Floridian",
    "Ohioan|Louisianan|Texan|New Mexican|Californian|Oregonian|Alaskan",
    "Mexican|Galician|Navarrese|Biscayan|Leonese|Santanderino|Coahuilan|Yucatecan",
    "Guatemalan|Chiapan|Honduran|Salvadoran|Nicaraguan|Costa Rican|Cuban|Hispaniolan",
    "Granadan|Venezuelan|Quitenian|Peruvian|Upper Peruvian|Chilean|Platine|Paraguayan|Uruguayan|Guyanese",
    "Paraense|Maranhense|Pernambucan|Bahian|Goyan|Grossense|Capixaba|Paulista|Carioca|Gaucho|Mineiro",
    "New South Welsh|Victorian|Queenslander|South Australian|Western Australian|Northern Australian|Tasmanian|New Zealander",
]

NAMES = {
# ------------------------------------------------------------ Western Europe
"en": """
*Annapolis Royal|*New Brunswick|*Avalon|*Lower Canada|*Upper Canada|*Rupert's Land|*Land of Desolation
*Maine|*New Hampshire|*New Connecticut|*Massachusetts Bay|*Rhode Island|*Connecticut|*New York|*New Jersey
*Pennsylvania|*Delaware|*Maryland|*Virginia|*North Carolina|*South Carolina|*Province of Georgia|*East Florida
*Ohio Country|*Carolana|*Lone Star Republic|*New Mexico Territory|*New Albion|*Oregon Country|*New Norfolk
+New Winchester|+New Carlisle|*Republic of Sonora|New Biscay|New Leon|New Santander|New Extremadura|*Campeachy
+New Wells|New Dorset|*Bay Settlement|New Devon|*Mosquito Coast|New Suffolk|*Cumberland Bay|*Hispaniola
*Providence Island|*Spanish Main|New Norwich|*South Sea Colony|+New Hereford|New Britannia|*River Plate|*New Australia|Eastern Bank|*British Guiana
*Amazon Company|+New London|*Lancaster's Land|All Saints Bay|+New Morecambe|New Northumbria|*Cavendish|New Sussex|New Hampton|New Essex|+New Somerton
*New South Wales|*Port Phillip|*Moreton Bay|*South Australia|*Swan River|*North Australia|*Van Diemen's Land|*Colony of New Zealand
""",
"sc": """
*Nova Scotia|New Galloway|New Orkney|*Glengarry|New Argyll|*Assiniboia|New Shetland
New Moray|New Buchan|New Atholl|New Fife|New Arran|New Angus|+Circin Ùr|*East Jersey
New Lothian|New Dunbar|+Stuartsland|+Lodainn Nuadh|*Cape Fear|*Stuarts Town|*New Inverness|New Carrick
+Co-Sheirm Ùr|+Jacobea|New Sutherland|New Badenoch|+Oirthir Òir|*New Caledonia|+Dalriada
+Montrosia|New Lennox|New Annandale|New Tweeddale|New Kintyre|New Menteith|New Strathmore|New Islay
+New Walls|New Cowal|New Skye|New Bute|*Poyais|New Mull|New Lewis|New Harris
*Caledonia|*Topo|+Càrn Eige Ùr|+Caledonia Australis|+New Whitburn|New Dunkeld|+Gleann Aibhne|+Coloinidh Tìr Ùr|New Berwick|+New Biggar
+Tìr Anndra|New Speyside|New Dundee|New Leith|New Rannoch|+New Wick|+Haly Spirit|+Saunt Paul|+New Perth|+New Haddington|+Dunfermline Ùr
New Forth|*Gippsland|New Nairn|New Kincardine|New Hebrides Coast|New Wigtown|New Jura|*New Edinburgh
""",
"ie": """
Nua-Chiarraí|Nua-Shligeach|*Talamh an Éisc|Nua-Chonnacht|Nua-Thír Eoghain|Nua-Árainn|Nua-Thoraigh
Nua-Mhaigh Eo|Nua-Liatroim|Nua-Chill Mhantáin|Nua-Ghaillimh|Nua-Chléire|Nua-Chill Dara|+Éire Nua|Nua-Lú
Nua-Uladh|Nua-Lagan|*New Ireland|Nua-Laighin|Nua-Inis Eoghain|Nua-Phort Láirge|Nua-Loch Garman|Nua-Chorcaigh
Nua-Mhí|+Tuilemhá|*San Patricio|Nua-Thiobraid Árann|+Cósta Óir|Nua-Dhún na nGall|+Sléibhte Creagacha
+Deasmhumhain Nua|Nua-Osraí|Nua-Bhréifne|Nua-Fhear Manach|Nua-Laois|Nua-Uíbh Fhailí|Nua-Iarmhí|Nua-Bhéarra
Nua-Cheatharlach|Nua-Chill Chainnigh|Nua-Dhún|Nua-Longfort|Nua-Mhuineachán|Nua-Ard Mhacha|Nua-Luimneach|+Oileáin Naomh Pádraig
+Uladh Nua|Nua-Áth Luain|Nua-Chábán|+Na Ceithre Cúige|Nua-Chruachan|*O'Higgins|*Tír an Bhrúnaigh|Nua-Chaiseal|Nua-Bhanda|Nua-Mhonsarat
*Irish Amazon|Nua-Cheann Sáile|Nua-Dhairbhre|Nua-Bhá Bheanntraí|+Uí Breasail|Nua-Choill Mhór|Nua-Naomh Pádraig|Nua-Ghleann Dá Loch|Nua-Bhinn Éadair|Nua-Ghalltacht|Nua-Eochaill
*Vinegar Hill|*Eureka|Nua-Bhanríon|Nua-Dheisceart|Nua-Iarthar|Nua-Thuaisceart|Nua-Reachlainn|*New Munster
""",
"wl": """
+Yr Alban Newydd|Penfro Newydd|*Cambriol|+Llydaw Newydd|Powys Newydd|Eryri Newydd|Yr Ynys Las
Dyfed Newydd|+Morgannwg Newydd|Mynyddoedd Gwyrddion|Ceredigion Newydd|Ynys Enlli Newydd|+Hafan Newydd|+Aberystwyth Newydd|Caerfyrddin Newydd
*Cambria|Aberhonddu Newydd|Tir Mair|+Afon Newydd|+Coety Newydd|Llŷn Newydd|+Caeredin Newydd|Fflorida Gymreig
*Gwlad Madog|*Madogwys|+Trefaldwyn Newydd|Maesyfed Newydd|+Caerdydd Newydd|Meirionnydd Newydd|+Gwlad yr Eira
+Lloegr Newydd|+Caer Newydd|+Gwynedd Newydd|Dinbych Newydd|Harlech Newydd|Conwy Newydd|Elfael Newydd|+Sanclêr Newydd
+Rhydychyn Newydd|+Bryn Newydd|+Machynlleth Newydd|Iâl Newydd|Emlyn Newydd|Llandaf Newydd|*Morganiaid|Barri Newydd
+Glyndŵr|Gwlad y Llynnoedd|Cadair Newydd|+Clwyd Newydd|+Bwcle Newydd|Gwalia Bell|*Y Wladfa|Tir Coch|Glannau'r Dwyrain|+Glamorgan Newydd
+Yr Amason|Maldwyn Newydd|*Nova Cambria|+Lerpwl Newydd|Dyfnaint Newydd|Coed Mawr|Ysbryd Glân|+Ceridigion Newydd|Abertawe Newydd|Peithiau'r De|Merthyr Newydd
De Cymru Newydd|Ballarat Gymreig|Tir y Frenhines|Awstralia'r De|Awstralia'r Gorllewin|Awstralia'r Gogledd|Ynys y De|Seland Gymreig
""",
"fr": """
*Acadie|*Rivière-Saint-Jean|*Terre-Neuve|Laurentie|*Pays d'en Haut|*Baie du Nord|Nouvelle-Islande
*Norembègue|+Nouvelle Guines|Monts Verts|*Port-Saint-Louis|*Refuge|Nouvelle-Bourgogne|*Nouvelle-Angoulême|*Lorraine d'Amérique
*Azilum|Nouvelle-Vendôme|Terre de Marie|+Nouvelle-Rivière|Nouvelle-Picardie|*Charlesfort|+Fleuve-Colbert|*Floride Française
*Belle-Rivière|*Louisiane|*Champ d'Asile|+Comantcherie|+Nouvelle-Toulon|+Nouvelle-Rhone|*Port-des-Français
+Nouvelle-Avignon|Nouvelle-Galice|*Sonore Française|Nouvelle-Biscaye|Nouveau-Léon|*Nouvelle-Barcelonnette|Nouvelle-Estrémadure|Nouvelle-Armorique
Nouvelle-Auvergne|Nouveau-Languedoc|Nouveau-Maine|Saint-Sauveur|Nouveau-Poitou|Côte Riche|Nouvelle-Saintonge|*Saint-Domingue
+Nouvelle Grenoble|+Nouvelle-Bergame|Nouvelle-Savoie|+Nouvelle-Normandie|+Nouvelle Amiens|*Araucanie et Patagonie|*Nouvel-Aveyron|*Nouvelle-Bordeaux|+Cisplatine|*Guyane Française
*Counani|*France Équinoxiale|Pernambouc|+Nouvelle-Périgeux|Nouveau-Berry|Grande Forêt|Saint-Esprit|Saint-Paul|*France Antarctique|Rivière du Sud|Mines Générales
Nouvelle-Galles du Sud|*Terre Napoléon|+Terre du Nord|*Terre de Baudin|*Terre de Leeuwin|Terre d'Arnhem|+Terre de Huile|*Akaroa
""",
"es": """
*Tierra de los Bretones|Nuevo Aranjuez|*Tierra Nueva|*Costa de Bacalaos|Alto Canadá|Nueva Cantabria|*Tierra del Labrador
*Norumbega|Nueva Castilla la Vieja|Montes Verdes|*Tierra de Esteban Gómez|Isla de Rodas|*Río de Buena Madre|*Tierra de San Antonio|+Nueva Santander
Nueva Salamanca|Nueva Segovia del Norte|*Bahía de Santa María|*Ajacán|*Tierra de Ayllón|*Santa Elena|*Guale|*La Florida
+Nueva Oropesa|*Luisiana|*Tejas|*Santa Fe de Nuevo México|*Las Californias|*Nutca|*Valdés
*Nueva España|*Nueva Galicia|*Nueva Navarra|*Nueva Vizcaya|*Nuevo Reino de León|*Nuevo Santander|*Nueva Extremadura|*Capitanía de Yucatán
*Capitanía de Guatemala|*Las Chiapas|*Comayagua|*Cuscatlán|*Provincia de Nicaragua|*Nuevo Cartago|*Fernandina|*La Española
*Nuevo Reino de Granada|*Capitanía de Venezuela|*Real Audiencia de Quito|*Nueva Castilla|*Charcas|*Nueva Toledo|*Río de la Plata|*Provincia Gigante de Indias|*Banda Oriental|*Guayana
*Marañón|Nueva Cáceres|+Tierra de la Vera Cruz|*Santa María de la Consolación|+Nueva Jaén|*Itatín|Espíritu Santo|+Nueva Santiago|Río de Enero|*La Guayrá|+Nuevo Santo
+Tierra Austral|+Tierra del Sol|*Austrialia del Espíritu Santo|+Tierra del Sur|+Tierra Occidental|Nueva Melilla|+Tierra del Humo|Nueva Zelandia Española
""",
"ct": """
+Nova Sardenya|Nova Empordà|Nova Terra de Bacallà|Nova Cerdanya|Nova Osona|+Nou Ebre|Nova Andorra
+Nova Sàsser|Nova Ripollès|Muntanyes Verdes|Nova Barcelona del Nord|+Nou Carxe|Nova Maresme|+Nova Amposta|+Nova Valls
Nova Segarra|Nova Penedès|Terra de Maria Catalana|Nova Tarragona|+Nova Terra|Nova Gandia|Nova Alacant|*Nova Menorca
+Nova Perpinyà|+Jacobínia|Nova Saragossa|+Nou Montblanc|*Alta Califòrnia|*Port de Catalunya|+Boreàlia
+Nou Urgell|Nova Osca|Nova Calataiud|Nova Jaca|Nova Pallars|Nova Montsià|Nova Daroca|Nova Eivissa
Nova Tortosa|Nova Priorat|Nova Dénia|Sant Salvador|Nova Mataró|Costa Rica Catalana|Nova Sitges|Nova Mallorca
+Tarragona d'Índies|*Nova Barcelona|Nova Montserrat|+Terres Altes|+Nova Manacor|Nova Catalunya|+Nova Aran|Nova Xàtiva|+Nova Vich|+Nova Obra
Amazònia Catalana|Nova Castelló|+Nova Cervera|Badia de Tots Sants|Nova Sobrarb|Gran Selva|Esperit Sant|+Nova Flix|Nova Roses|Riu Gran del Sud|+Nou Sant
Nova Gal·les Catalana|Nova Vic|Terra de la Reina|Austràlia del Sud|Austràlia Occidental|Nova Alguer|Nova Sardenya Austral|Nova Zelanda Catalana
""",
"bq": """
*Placentia|Arratia Berria|*Ternua|Nerbioi Berria|Araba Berria|Zuberoa Berria|Groenlandia Euskalduna
Lapurdi Berria|Baztan Berria|Mendi Berdeak|Donostia Berria|Izaro Berria|Hondarribia Berria|Bilbo Berria|Getxo Berria
Nafarroa Berria|Lekeitio Berria|Mariaren Lurra|Gasteiz Berria|Bermeo Berria|Getaria Berria|Zarautz Berria|Florida Euskalduna
Oñati Berria|Baiona Berria|Tolosa Berria|*Oñateren Lurra|Kalifornia Berria|Busturia Berria|Iparralde Berria
Euskal Herri Berria|Urola Berria|Sonora Euskalduna|*Durango|Monterrei Berria|Urdaibai Berria|Saltillo Euskalduna|Mundaka Berria
Azpeitia Berria|Loiola Berria|Ondarroa Berria|Salbatzaile Santua|Elorrio Berria|Kosta Aberatsa|Habana Euskalduna|Orio Berria
Balmaseda Berria|*Caracas Konpainia|Aralar Berria|Gipuzkoa Berria|Potosi Euskalduna|Arauko Euskalduna|*Buenos Aires Berria|Erronkari Berria|*Montebideo Berria|Markina Berria
*Aguirreren Lurra|Pasaia Berria|Deba Berria|Santu Guztien Badia|Tutera Berria|Irati Berria|Espiritu Santua|San Paulo Berria|Plentzia Berria|Bidasoa Berria|Somorrostro Berria
Hegoalde Berria|Lizarra Berria|Erreginaren Lurra|Hegoaldeko Lurra|Mendebalde Berria|Arno Berria|Elkanoren Lurra|Zeelanda Euskalduna
""",
"pt": """
*Terra dos Fagundes|+Nova Diu|*Terra Nova dos Bacalhaus|*Terra dos Corte-Real|Alto Canadá Lusitano|+Novo Minho|*Terra do Lavrador
+Nova Lisboa|+Novo Aveiro|Montes Verdes Lusitanos|+Nova Covilhã|Ilha de Rodes|Nova Braga|+Nova Bergantina|Nova Aveiro
Nova Évora|Nova Setúbal|Terra de Maria|+Nova Bragança|Nova Sagres|Nova Lagos|+Nova Tessália|+Novo Porto
Nova Coimbra|+Afonsia|*Lusitania|Novo México Lusitano|*Terra de Cabrilho|+Nova Esperança|Alasca Lusitana
+Nova Portugal|Nova Galiza|+Nova Galícia|Nova Biscaia|+Nova Nazaré|+Nova Olivença|Nova Estremadura|Iucatã
+Nova Guarda|Nova Portalegre|Honduras Lusitana|São Salvador|+Nova Barbacena|Costa Rica Lusitana|+Caraíbas|Ilha Espanhola
+Colombo|+Venezinha|Quito Lusitano|*Terra de Aleixo Garcia|+Nova Estremoz|Chile Lusitano|*Rio da Prata|*Guairá|*Colónia do Sacramento|*Cabo do Norte
*Grão-Pará|*Maranhão|*Nova Lusitânia|*Baía de Todos os Santos|*Goiás|*Mato Grosso|*Vila Velha|*São Vicente|*São Sebastião do Rio de Janeiro|*Continente de São Pedro|*Minas Gerais
*Java a Grande|Nova Sintra|Terra da Rainha|Austrália Meridional|Austrália Ocidental|Nova Timor|Nova Madeira|Nova Zelândia Lusitana
""",
"nl": """
*Nova Hollandia|Nieuw-Brabant|Nieuw-Terschelling|Nieuw-Gelderland|+Nieuw-Haag|Nieuw-Friesland|Nieuw-Spitsbergen
*Pentagouet|Nieuw-Drenthe|Groene Bergen|*Vossenhaven|*Roodt Eylandt|*Huis de Hoop|*Nieuw-Nederland|*Pavonia
*Zuidrivier|*Zwaanendael|Marialand|+Maagdland|Nieuw-Scheveningen|Nieuw-Leiden|Nieuw-Delft|Nieuw-Vlaanderen
+Nieuw Brussel|+Willemania|*Bastrop|Nieuw-Limburg|+Westelijke Provincies|+Nieuw-Schuyler|+Noordland
+Oranje|Nieuw-Breda|Nieuw-Nijmegen|Nieuw-Zutphen|Nieuw-Leeuwarden|Nieuw-Veere|Nieuw-Kampen|+Nieuw-Zwolle
Nieuw-Gent|Nieuw-Brugge|Nieuw-Vlissingen|+Nieuw-Dordrecht|*Blauvelt|Rijke Kust|*Matanzas|+Nieuw Haarlem
Nieuw-Maastricht|*Araya|+Nieuw-Hilversoom|+Zuidpatroonia|+Nieuw-Harmelen|*Brouwershaven|*Statenland|Nieuw-Hoorn|Oostelijke Oever|*Suriname
*Orange aan de Amazone|*Sint-Lodewijk|*Nieuw-Holland|*Allerheiligenbaai|+Nieuw-Groningen|+Nieuw-Meppel|Heilige Geest|+Nieuw-Middelburg|+Nieuw-Utrecht|+Nieuw-Drachten|Nieuw-Luik
+Nieuw-Zuid-Wales|+Victorie|*Carpentaria|*Nuytsland|*Eendrachtsland|*Arnhemsland|*Van Diemensland|*Nieuw-Zeeland
""",
"de": """
*Lunenburg|+Neu-Braunschweig|Neu-Helgoland|Neu-Westfalen|*Neu-Berlin|Neu-Pommern am Eismeer|Neu-Rügen
*Waldoboro|Neu-Harz|Grüne Berge|+Neu-Eulenburg|Neu-Fehmarn|Neu-Hessen|*Neu-Pfalz|Neu-Lübeck
*Deitscherei|Neu-Bremen|Neu-Baden|*Germanna|*Neu-Bern|*Purrysburg|*Ebenezer|Neu-Brandenburg
+Neu-Offenburg|*Deutsche Küste|*Neu-Braunfels|Neu-Tirol|*Anaheim|*Aurora|+Nordland
Neu-Österreich|+Neu-Demmin|Neu-Steiermark|Neu-Kärnten|Neu-Franken|*Karlshafen|Neu-Thüringen|*Villa Carlota
*Verapaz|+Neu-Lindau|Neu-Holstein|Neu-Salzburg|*Karlsstadt|Neu-Schaffhausen|Neu-Memel|Neu-Gottorf
+Neu-Rügenwalde|*Klein-Venedig|Neu-Graubünden|*Pozuzo|Neu-Sachsen|*Neu-Braunau|*Neu-Helvetien|*Neu-Germania|Neu-Anhalt|*Hanauisch-Indien
+Neuendenwald|+Neu-Hannover|+Neu-Werlte|*Leopoldina|Neu-Würzburg|Neu-Böhmerwald|*Santa Leopoldina|Neu-Koblenz|*Neu-Freiburg|*Neu-Hamburg|Neu-Erzgebirge
+Neu-Friedrichsburg|*Westgarthtown|+Neu-Straßburg|*Hahndorf|Neu-Danzig|*Hermannsburg|Neu-Usedom|*Sankt Paulidorf
""",
# ------------------------------------------------------------ Scandinavia
"se": """
+Nya Karlö|+Nya Skövde|+Nya Wäsby|Nya Dalarna|+Nya Skokloster|+Nya Johannishus|Nya Västerbotten
Nya Ångermanland|+Nya Halmstad|Gröna Bergen|Nya Marstrand|Nya Ven|Nya Östergötland|Nya Stockholm|*Nya Elfsborg
*Nya Göteborg|*Nya Sverige|Nya Gripsholm|+Nya Vänersborg|+Nya Sigtuna|Nya Blekinge|+Nya Falköping|Nya Florida
Nya Västmanland|+Gustavia|*Svenska Texas|+Nya Dahlberg|+Nya Finland|+Nya Västerås|+Nordlandet
+Mexika|Nya Södermanland|+Nya Paskau|Nya Hälsingland|Nya Medelpad|Nya Sundsvall|Nya Falun|+Nya Boxholm
Nya Kalmar|Nya Växjö|Nya Malmö|Sankt Salvator|Nya Lund|Rika Kusten|+Västindien|*Sankt Barthélemy
+Gardaria|*Barima|+Nya Görväln|+Höglandet|Nya Sala|Nya Norrköping|+Silverlandet|Nya Örebro|Nya Kristianstad|Nya Guyana
Nya Vänern|Nya Gävle|+Nya Vallentuna|Alla Helgons Vik|Nya Mora|Stora Skogen|Helige Ande|+Nya Klockrike|Nya Mälaren|Nya Österlen|Nya Kopparberg
Nya Vättern|Nya Siljan|Drottningens Land|Nya Sydlandet|Nya Västerlandet|Nya Nordlandet|Nya Gotland|*Solanders Land
""",
"dk": """
Ny Jylland|+Ny Hammershus|Ny Læsø|+Ny Løsning|+Ny Rødding|*Nova Dania|*Grønlandske Handel
Ny Thy|Ny Vendsyssel|Grønne Bjerge|Ny Roskilde|Ny Samsø|Ny Odense|+Ny Danmark|*Jonas Broncks Land
+Ny Tengnagel|Ny Møn|Marias Land|+Ny Kalundborg|+Ny Odder|Ny Lolland|+Ny Stockfleth|Ny Florida
Ny Djursland|+Christiania|*Danevang|Ny Randers|*Solvang|+Ny Farum|*Beringsland
+Ny Skåne|+Ny Måbjerg|+Ny Malmø|+Ny Langå|Ny Kolding|Ny Esbjerg|Ny Horsens|Ny Bornholm
+Ny Holbæk|Ny Slagelse|+Ny Brønderslev|Sankt Salvator i Vest|Ny Nakskov|+Ny Fløng|Ny Amager|*Sankt Croix
+Syv Byer|Ny Assens|Ny Himmelbjerget|+Højland|Ny Silkeborg|Ny Skagen|*Tandil|Ny Fredericia|Ny Korsør|+Ny Dyrehave
+Ny Vejle|Ny Saltholm|+Ny Søndergaard|Allehelgensbugten|Ny Rold Skov|Den Store Skov|Helligånden|+Ny Skive|Ny Øresund|Ny Tønder|*Lunds Land
*Jørgen Jürgensens Land|Ny Kronborg|Dronningens Land|Sydlandet|Vestlandet i Syd|Nordlandet i Syd|Ny Ærø|*Dannevirke
""",
"no": """
*Hóp|Ny Sunnmøre|*Vinland|*Markland|Ny Gudbrandsdal|*Helluland|*Grœnland
Norumbega Norrøna|Ny Telemark|Grønne Fjell|*Leifsbudir|Ny Karmøy|Ny Agder|*Ny Norge|Ny Østfold
*Oleana|Ny Larvik|Ny Rogaland|*Hvítramannaland|Ny Vestfold|Ny Stavanger|Ny Arendal|Ny Florida Norrøna
*Koshkonong|Ny Bergen|*Bosque|Ny Hallingdal|+Vestlige Provinser|*Bella Coola|+Bjørnfjella
+Oldenland|Ny Romsdal|Ny Valdres|Ny Setesdal|Ny Hedmark|Ny Toten|Ny Hadeland|+Ny Tretten
Ny Nidaros|Ny Voss|Ny Lofoten|Sankt Olav|Ny Vesterålen|+Ny Sudreyjar|+Vestindia|Ny Island
+Eriksonia|Ny Fjordane|Ny Jotunheimen|+Høylandet|Ny Røros|Ny Nordfjord|+Sølvland|Ny Hamar|Ny Drammen|Ny Moss
+Tupiriket|Ny Senja|Ny Tromsø|+Ny Vingnes|Ny Østerdalen|Storskogen|Den Hellige Ånd|*Ny Joinville|Ny Harstad|Ny Jæren|+Ny Oscarsborg
Ny Sørlandet|Ny Haugesund|Ny Bodø|Ny Nordmøre|Ny Vestlandet|Ny Nordland|Ny Svolvær|*Norsewood
""",
"fi": """
Uusi Ahvenanmaa|Uusi Satakunta|Uusi Utö|Uusi Savo|Uusi Kainuu|Uusi Lappi|Uusi Petsamo
Uusi Karjala|Uusi Kuusamo|Vihreät Vuoret|Uusi Turku|Uusi Hanko|Uusi Porvoo|Uusi Helsinki|Uusi Espoo
Uusi Karjalankannas|*Finns Point|Uusi Mora|Uusi Uusimaa|Uusi Rauma|Uusi Naantali|Uusi Kotka|*Lantana
Uusi Suomi|Uusi Pori|Uusi Häme|Uusi Lahti|Uusi Sampo|*Sointula|*Sitkan Suomi
Uusi Pohjanmaa|Uusi Tampere|Uusi Lohja|Uusi Kuopio|Uusi Mikkeli|Uusi Hamina|Uusi Joensuu|Uusi Saimaa
Uusi Lieksa|Uusi Iisalmi|Uusi Raahe|Pyhä Pelastaja|Uusi Kokkola|Rikas Rannikko|*Itabo|*Viljavakka
Uusi Vaasa|Pikku Venetsia|Uusi Koli|Uusi Kalevala|Uusi Outokumpu|Uusi Inari|*Colonia Finlandesa|Uusi Jyväskylä|Uusi Kymi|Uusi Oulujoki
Uusi Päijänne|Uusi Kemi|Uusi Tornio|Pyhäinlahti|Uusi Kajaani|Suuri Metsä|Pyhä Henki|Pyhä Paavali|*Penedo|Uusi Seinäjoki|Uusi Orijärvi
Uusi Lappeenranta|Uusi Imatra|Uusi Ulvila|Eteläinen Maa|Läntinen Maa|Pohjoinen Maa|Uusi Suursaari|Uusi Porkkala
""",
# ------------------------------------------------------------ Italy
"it": """
+Nuova Dalmazia|Nuova Carnia|*Terra Nova di Caboto|+Nuova Brazza|Nuova Lombardia|+Nuova Gorizia|*Frislanda
*Norumbega di Verrazzano|Nuova Aosta|Monti Verdi|Nuova Genova|*Isola Luisa|Nuova Brescia|*Santa Margherita|+Nuova Istria
Nuova Padova|Nuova Ravenna|Terra di Maria|+Arcadia Nuova|*Selva dei Lauri|+Nuova Rimini|+Nuova Lazio|Nuova Sicilia
*Terra di Vigo|*Terra di Tonti|Nuova Puglia|*Nuova Cibola|*Nuova Asti|Nuova Trieste|*Terra di Malaspina
*Nuova Italia|+Nuova Galilea|*Terra di Chino|+Nuova Palmira|Nuova Parma|Nuova Ancona|Nuova Basilicata|Nuova Malta
Nuova Umbria|Nuova Perugia|+Nuova Marano|San Salvatore|Nuova Modena|*San Vito|+Indie Occidentali|*Nuova Isabella
*Terra di Codazzi|*Piccola Venezia|+Nuova Aosta del Sud|+Nuova Cisalpina|Nuova Carrara|*Capitan Pastene|Nuova Savona|Nuovo Molise|*Repubblica di Garibaldi|*Nuova Toscana
*Amazzonia Toscana|Nuova Taranto|Nuova Otranto|Baia di Ognissanti|+Amazzonia|Nuova Maremma|*Nuova Trento|*Nuova Milano|Nuova Napoli|*Nuovo Veneto|Nuova Iglesias
*Nuova Italia Australe|Nuova Siena|*Terra dei Razza|Nuova Calabria|Nuova Cagliari|Nuova Pantelleria|Nuova Sardegna|Nuova Pisa
""",
# ------------------------------------------------------------ Baltic
"cu": """
Jaunventspils|Jaunkandava|Jaunsala|Jaunvidzeme|Jaunlatgale|Jaunsamogitija|Jaunsamsala
Jaunsigulda|Jaunalūksne|Zaļie Kalni|Jaunliepāja|Jaunkolka|Jauncēsis|Jaunrīga|Jaunogre
Jaunzemgale|Jaunbauska|Marijas Zeme|Jaunvalmiera|Jauntukums|Jaunsaldus|Jaunpāvilosta|Jaunengure
Jaunrēzekne|Jaundaugava|Jaunkuldīga|Jaunludza|Jaunjūrmala|Jaunsabile|Jaunhijumā
Jaunlivonija|Jaunselpils|Jaunmadona|Jaungulbene|Jauntalsi|Jaunaizpute|Jaundobele|Jaunroja
Jaunkrāslava|Jaunpreiļi|Jaunmazsalaca|Pestītāja Zeme|Jaunlimbaži|Bagātais Krasts|Jaunjelgava|Jaunkabile
Jaunmītava|*Tobago|Jaungaiziņš|Jauncarnikava|Jaunstende|Jaungrobiņa|Sudraba Upe|Jaunvalka|Jaunsalacgrīva|*Jaunkurzeme
*Hercoga Jēkaba Zeme|Jaunsloka|Jaunkurland|Visu Svēto Līcis|Jaunlielvārde|Lielais Mežs|Svētais Gars|*Varpa|Jaunlīvzeme|Jaunsēlija|Jaunskrīveri
Jauntallina|Jauntartu|Karalienes Krasts|Jaunpērnava|Rietumzeme|Ziemeļzeme|Jaunmuhu|Jaunnarva
""",
"lt": """
Naujoji Palanga|Naujasis Skuodas|Naujoji Neringa|Naujoji Aukštaitija|Naujoji Žemaitija|Naujieji Anykščiai|Naujoji Nida
Naujoji Utena|Naujieji Molėtai|Žalieji Kalnai|Naujoji Klaipėda|Naujoji Juodkrantė|Naujieji Kėdainiai|Naujasis Vilnius|Naujieji Trakai
*Šenandoras|Naujasis Jurbarkas|Marijos Žemė|Naujoji Kernavė|Naujoji Šilutė|Naujoji Tauragė|Naujieji Prienai|Naujasis Birštonas
*Čikagos Lietuva|Naujasis Nemunas|Kosciuškos Žemė|Naujoji Dzūkija|Naujieji Druskininkai|Naujieji Biržai|Naujoji Rusnė
*Naujoji Lietuva|Naujoji Suvalkija|Naujasis Alytus|Naujoji Varėna|Naujoji Merkinė|Naujoji Punia|Naujieji Seinai|Naujoji Ventė
Naujasis Panevėžys|Naujasis Rokiškis|Naujoji Kretinga|Išganytojo Žemė|Naujoji Plungė|Turtingasis Krantas|Naujieji Telšiai|Naujieji Mažeikiai
Naujasis Kaunas|Mažoji Venecija|Naujieji Medininkai|*Domeikos Žemė|Naujasis Aukštojas|*Domeika|Sidabro Upė|Naujoji Marijampolė|Naujasis Vilkaviškis|Naujoji Šventoji
Naujasis Neris|Naujieji Kuršiai|Naujieji Gargždai|Visų Šventųjų Įlanka|Naujoji Ukmergė|Didžioji Giria|Šventoji Dvasia|*Vila Zelina|Naujieji Zarasai|*Iži|Naujieji Šiauliai
Naujoji Pietinė|Naujasis Joniškis|Karalienės Žemė|Pietų Žemė|Vakarų Žemė|Šiaurės Žemė|Naujoji Tasmanija|Naujoji Zelandija Lietuvių
""",
# ------------------------------------------------------------ Central and Eastern Europe
"pl": """
+Polnocne|*Nowe Wilno|Nowy Hel|*Kaszuby|Nowe Podlasie|+Nowy Modlin|Nowa Warmia
+Nowe Prusy|Nowy Augustów|Zielone Góry|Nowy Elbląg|Nowy Wolin|Nowe Kujawy|+Nowa Korona|*Ziemia Niemcewicza
*Ziemia Pułaskiego|Nowy Toruń|Ziemia Maryi|*Nowe Jamestown|Nowy Zamość|+Nowa Rugia|*Sawanna Pulaskiego|Nowa Galicja
*Nowa Polonia|+Wladyslawia|*Panna Maria|Nowe Podole|*Arden Modrzejewskiej|+Nowa Rudnica|*Ziemia Beniowskiego
+Nowy Slask|Nowa Wielkopolska|Nowe Roztocze|Nowe Kielce|Nowy Halicz|Nowy Przemyśl|Nowy Sandomierz|Nowy Kołobrzeg
Nowy Radom|Nowe Opole|Nowy Sącz|Święty Zbawiciel|Nowy Kalisz|Bogate Wybrzeże|+Indie Zachodnie|*Cazale
+Nowa Wizna|Mała Wenecja|+Góry Andy|*Ziemia Malinowskiego|Nowa Warszawa|*Ziemia Domeyki|+Nowy Port|Nowy Paragwaj|Nowy Płock|Nowa Wisła
+Nowy Królewiec|Nowy Puck|*Ziemia Arciszewskiego|Zatoka Wszystkich Świętych|Nowe Mazowsze|Wielka Puszcza|*Águia Branca|*Nowa Polska|+Nowy Lwów|Nowe Pokucie|+Nowy Lublin
*Ziemia Strzeleckiego|*Góra Kościuszki|Ziemia Królowej|*Polish Hill River|Ziemia Zachodnia|Ziemia Północna|Nowy Bałtyk|Nowe Żuławy
""",
"cz": """
Nová Orava|Nový Liptov|Nový Žitný Ostrov|Nová Morava|Nové Slezsko|Nová Šumava|*Nový Herrnhut
Nové Krkonoše|Nový Náchod|Zelené Hory|Nové Podkrkonoší|Nová Kampa|Nový Kolín|*Herrmanova Země|Nová Litomyšl
*Betlém|*Česká Řeka|*Panství Bohemia|Nová Praha|*Wachovia|Nová Olomouc|*Moravská Savannah|Nové Teplice
*Schoenbrunn|Nové Povltaví|*Texaská Praha|Nová Žilina|Nová Plzeň|Nové Jeseníky|Nové Beskydy
Maxmiliánova Země|Nová Haná|*Kellerova Země|Nová Vysočina|Nové Brno|Nový Cheb|Nové Znojmo|Nové Podyjí
Nová Třeboň|Nový Písek|Nový Tábor|Svatý Salvátor|*Moravské Bluefields|Bohaté Pobřeží|Nová Jihlava|Nový Trenčín
Nové Čechy|Malé Benátky|Nový Spiš|*Haenkova Země|Nový Jáchymov|Nová Nitra|Stříbrná Řeka|*Fričova Země|Nový Hradec|*Moravský Suriname
*Fritzova Země|Nová Opava|Nový Ústí|Zátoka Všech Svatých|Nové Domažlice|*Vrazova Země|Duch Svatý|*Baťatuba|Nový Vyšehrad|Nové Podunají|*Kubíčkova Země
Nový Zlín|Nové Kladno|Královnina Země|Jižní Země|Západní Země|Severní Země|Nový Slavkov|*Puhoi
""",
"hu": """
+Árkádia|Új-Heves|*Parmenius Földje|Új-Dunántúl|Új-Szepesség|Új-Máramaros|Új-Jegesföld
Új-Bereg|Új-Ugocsa|Zöld-hegyek|Új-Pozsony|Új-Margitsziget|Új-Győr|+Új-Magyarország|Új-Komárom
Új-Csanád|Új-Baranya|Mária Földje|Új-Somogy|Új-Zala|*Kováts Földje|Új-Bácska|Új-Fiume
Új-Debrecen|+Istvánföld|Új-Hortobágy|*Xántus Földje|*Haraszthy Földje|Új-Kolozsvár|*Benyovszky Földje
+Új-Pannónia|Új-Szeged|Új-Bihar|Új-Csík|Új-Arad|Új-Temes|Új-Eger|Új-Balaton
Új-Vas|Új-Tolna|Új-Fejér|Szent Megváltó|Új-Veszprém|Gazdag Part|+Nyugat-India|Új-Gyula
Új-Erdély|Kis-Velence|Új-Hargita|+Kárpátia|Új-Selmecbánya|Új-Kunság|*Czetz Földje|*Orosz László Földje|Új-Mohács|Új-Tisza
Új-Duna|Új-Zemplén|Új-Szolnok|Mindenszentek-öböl|Új-Bakony|*Szentmártonyi Földje|Szentlélek|*Árpádfalva|Új-Esztergom|Új-Gömör|Új-Körmöcbánya
Új-Sopron|Új-Tokaj|Királynő Földje|Déli Föld|Nyugati Föld|Északi Föld|Új-Fertő|Új-Hajdú
""",
"ro": """
Noua Constanța|Noua Suceava|Noua Sulina|Noua Moldovă|Noua Bucovina|Noul Maramureș|Noul Ceahlău
Noul Neamț|Noua Bistrița|Munții Verzi|Noua Brăila|Insula Șerpilor Nouă|Noul Iași|Noul București|Noul Galați
Noua Muntenie|Noua Prahova|Țara Mariei|Noua Vlașcă|Noua Craiova|Noua Mehedinți|Noul Buzău|Noua Mangalia
Noua Ialomiță|Noul Argeș|Dunărea Texană|Noua Oltenie|Noul Mureș|Noul Cluj|Noua Putna
Noua Românie|Noul Bihor|Noua Crișana|Noul Făgăraș|Noul Sibiu|Noua Tulcea|Noul Banat|Noua Letea
Noul Târgoviște|Noua Hunedoara|Noua Vrancea|Sfântul Mântuitor|Noul Bârlad|Coasta Bogată|Noul Snagov|Noul Hațeg
Noua Transilvanie|Mica Veneție|Noii Carpați|Noua Alba|Noua Roșia Montană|*Țara lui Popper|Râul de Argint|Noul Bărăgan|Noul Giurgiu|Noul Olt
Noua Dunăre|Noua Vâlcea|Noul Teleorman|Golful Tuturor Sfinților|Noua Dobroge|Noii Codri|Duhul Sfânt|Sfântul Pavel|Noul Tomis|Noua Câmpie|Noua Baia Mare
Noul Sud|Noul Gorj|Țara Reginei|Țara Sudică|Țara Apusului|Țara de Miazănoapte|Noua Ada Kaleh|Noua Zeelandă Română
""",
"ru": """
Novaya Karelia|Novy Ladoga|Novye Solovki|Novy Pskov|Novaya Vologda|Novaya Yugra|*Grumant
Novaya Pechora|Novy Valday|Zelyonye Gory|Novy Petersburg|Novy Valaam|Novaya Tver|+Novaya Rossiya|Novaya Kolomna
*Zemlya Golitsyna|Novy Yaroslavl|Zemlya Marii|Novaya Ryazan|Novaya Kostroma|Novy Voronezh|Novaya Tavrida|*Sankt-Peterburg Floridskiy
Novaya Kaluga|+Novy Novgorod|Novy Don|+Novaya Lunnaya|*Fort Ross|*Zemlya Rezanova|*Russkaya Amerika
+Meksika|Novy Smolensk|Novy Astrakhan|Novy Tambov|Novy Saratov|Novy Azov|+Novaya Sibir|Novy Krym
Novaya Tula|Novy Bryansk|Novy Oryol|Svyatoy Spas|Novy Rostov|Bogaty Bereg|Novy Kronstadt|Novy Murom
Novy Kazan|Malaya Venetsiya|Novy Altay|+Andy|Novy Nerchinsk|Novaya Kamchatka|Serebryanaya Reka|*Russky Ochag|*San-Khavyer|Novaya Dvina
Novaya Kama|Novy Arkhangelsk|Novy Tsaritsyn|Zaliv Vsekh Svyatykh|Novy Simbirsk|*Zemlya Langsdorfa|Svyatoy Dukh|Svyatoy Pavel|*Mandioka|Novaya Kuban|Novy Yekaterinburg
*Russky Mys|Novy Suzdal|*Bereg Maklaya|Yuzhnaya Zemlya|Zapadnaya Zemlya|Severnaya Zemlya Avstralii|Novaya Mezen|*Zemlya Bellinsgauzena
""",
"ua": """
Nova Volyn|Nove Polissya|Novy Zmiiny|Nova Pidlyasha|*Nova Bukovyna|*Kanadska Ukraina|Nova Belaya Vezha
Novy Polatsk|Novy Vitsebsk|Zeleni Hory|Novy Chernihiv|Nova Khortytsia|Novy Minsk|Novy Kyiv|Novy Hrodna
*Shenandoah Ruska|Nova Poltava|Zemlya Mariyi|Nova Sich|Novy Bratslav|Nova Uman|Nova Kherson|Nova Odesa
Nova Slobozhanshchyna|Novy Dnipro|Nova Zaporizhzhia|Nove Pokuttya|*Zemlya Honcharenka|Nova Zelena Ukraina|Novy Chornobyl
Nova Ukraina|Novy Turau|Novy Pinsk|Nova Chorna Rus|Novy Navahrudak|Novy Ochakiv|Novy Kremenets|Nova Tavriya
Novy Lutsk|Novy Ostroh|Nova Vinnytsia|Svyaty Spas|Novy Kodak|Bahaty Bereh|Novy Perekop|Nova Balta
Nova Halychyna|Mala Venetsiya|Novi Karpaty|Novy Halych|Novy Drohobych|Nova Vovcha|*Apostoles|*Encarnación Ruska|*San Javier|Nova Desna
Nova Prypyat|Novy Zhytomyr|Novy Korsun|Zatoka Vsikh Svyatykh|Nova Cherkasy|Nova Pushcha|Svyaty Dukh|Svyaty Pavlo|Nova Yalta|*Prudentópolis|Nova Solotvyna
Novy Pivden|Nova Rivne|Zemlya Korolevy Ruska|Pivdenna Zemlya|Zakhidna Zemlya|Pivnichna Zemlya|Novy Berezan|Nova Zelandiya Ruska
""",
# ------------------------------------------------------------ South-Eastern Europe
"yu": """
Nova Istra|Novi Kvarner|Novi Hvar|Nova Slavonija|Nova Kranjska|Novi Triglav|Nova Sniježna Zemlja
Nova Koruška|Nova Štajerska|Zelene Gore|Novi Dubrovnik|Novi Vis|Novi Maribor|Novi Beograd|Novi Zadar
Nova Slavija|Novi Šibenik|Marijina Zemlja|Nova Crvena Hrvatska|*Croatan|Nova Krajina|Novi Split|Nova Dalmacija
*Baragina Zemlja|*Plaquemines Dalmatinski|Nova Posavina|Nova Hercegovina|Nova Boka|Nova Lika|Nova Aljaska Slavenska
Nova Ilirija|Nova Šumadija|*Konšćakova Zemlja|*Ratkajeva Tarahumara|Nova Bosna|Novi Kotor|Novo Kosovo|*Paletinova Zemlja
Nova Raška|Novi Prizren|Novi Skadar|Sveti Spas|Nova Zeta|Bogata Obala|Novi Krk|Novi Brač
Nova Hrvatska|Mala Venecija|Nova Stara Planina|*Nova Ragusa|Novo Brdo|*Antofagasta Dalmatinska|Srebrna Rijeka|Nova Vojvodina|Novi Drač|Novi Lošinj
Nova Sava|Nova Neretva|Nova Gracisa|Zaljev Svih Svetih|Novi Srem|Nova Arbanija|Sveti Duh|Sveti Pavao|Nova Sofija|Nova Trakija|Nova Srebrenica
Nova Južna Slavija|Novi Plovdiv|Kraljičina Zemlja|Južna Zemlja|Zapadna Zemlja|Sjeverna Zemlja|Novi Cres|Nova Podgora
""",
"gr": """
+Arkadhia|Nea Thessalia|Nea Thasos|+Nea Pylos|Nea Ipiros|Yperborea|*Thoule
+Nea Nicea|+Nea Karkathion|Prasina Ori|Nea Athina|*Nea Rodos|Nea Korinthia|+Nea Gi|Nea Attiki
Nea Filadelfeia|Nea Argolida|+Nea Syrakuse|+Nea Chalchadon|Nea Korfos|Nea Monemvasia|+Nea Cherson|*Nea Smyrni
Nea Voiotia|+Antigoni|+Nea Athena|Nea Kilikia|+Nea Ptolemaia|*Gi tou Foka|*Gi tou Delarof
+Nea Kappadokia|Nea Pontos|+Nea Sinope|Nea Kozani|Nea Ioannina|+Nea Adrianople|Nea Edessa|Nea Kriti
Nea Chios|Nea Lesvos|+Nea Limani|Agios Sotiras|Nea Nafplio|Plousia Akti|Nea Kypros|+Thitikonesia
+Kassanthros|Mikri Venetia|+Nea Trezbizond|*Nea Kandia|+Nea Sparti|Nea Mani|+Asimogi|Nea Lakonia|Anatoliki Ochthi|Nea Zakynthos
*Amazones|Nea Lefkada|Nea Patra|Kolpos Agion Panton|+Nea Selefkia|Nea Pindos|Agio Pnevma|Agios Pavlos|Nea Thessaloniki|+Nea Iostinianopolis|Nea Siderokafsia
Nea Avstralia Ellinon|Nea Ithaki|Gi tis Vasilissas|Notia Gi|*Neo Kastellorizo|*Nea Kalymnos|Nea Kythira|+Nea Anchialos
""",
# ------------------------------------------------------------ East Asia (dc_east_asian_colonizers)
"zh": """
Haidong|Songlin|Xueyu|Beihe|Wuhu|=Zhongrong|Bingzhou
Xin Liaodong|Baishan|Qingshan|Xin Dengzhou|Penglai|Xin Laizhou|Xin Hangzhou|Xin Songjiang
Xin Huizhou|Xin Ningbo|Xin Shaoxing|Xin Suzhou|Xin Wenzhou|Xin Taizhou|Xin Fuzhou|Huazhou
Xin Hubei|Dahe|=Hexu|=Dayan|=Sanbao|=Xiazhou|=Tangwan
*Fusang|Xin Quanzhou|=Xingtian|=Yinshan|Xin Taiyuan|Xin Luoyang|Xin Datong|Yucheng
Huoshan|Xin Guilin|Xin Leizhou|Xin Chaozhou|Liangyang|Jin'an|Tangdao|Xin Qiongzhou
Cuiling|Shuicheng|Chidao|Xin Chang'an|Gaoyuan|Changhai|Yinhe|Xin Jiangxi|Xin Yangzhou|Xin Guangxi
Dajiang|Xin Zhangzhou|Dongjiao|Haiwan|Xin Guizhou|Milin|Xin Xiamen|Xin Guangzhou|*Chayuan|Nanyuan|Baoshan
=Xinxiang|*Xin Jinshan|=Weizhou|=Nanshan|=Zhusha|=Yuzhou|=Cuiyan|=Changyun
""",
"ja": """
Higashijima|Shin-Sendai|Tarajima|Shin-Echigo|Goko|Kitano|Yukiguni
Shin-Nanbu|Shirayama|Aoyama|Shin-Mito|Kojima|Shin-Shimosa|Shin-Edo|Shin-Musashi
Shin-Kai|Shin-Sagami|Shin-Izu|Shin-Owari|Shin-Mikawa|Shin-Ise|Shin-Kii|Hanashima
Shin-Mino|Okawa|Musashino|Akaiwa|*Wakamatsu|=Kaigan|=Hokkaigan
*Nobisupan|Shin-Tosa|Shin-Hitachi|Ginzan|Shin-Shinano|Shin-Suruga|Shin-Hida|Shin-Awa
Hinoyama|*Enomoto|Shin-Iyo|Shin-Sanuki|Futaumi|Shin-Hyuga|Satojima|Shin-Awaji
Shin-Bizen|Shin-Settsu|Sekido|Shin-Satsuma|*Okinawa-mura|Nagahama|Ginkawa|Shin-Kaga|Shin-Noto|Shin-Higo
*Tomeasu|Shin-Hizen|Shin-Nagato|Shin-Harima|Shin-Tanba|Omori|Shin-Tango|*Kasato|Shin-Nagasaki|Shin-Izumo|Takarayama
Shin-Choshu|Shin-Hirado|Shin-Bungo|Minamihama|*Burumu|Shin-Ryukyu|Shin-Sado|Shin-Tsushima
""",
"ko": """
Sin-Haeju|Sin-Ganggye|Daeguseom|Sin-Hamheung|Oho|Bukji|Bingdo
Sin-Uiju|Baeksan|Cheongsan|Sin-Incheon|Jageunseom|Sin-Suwon|Sin-Hanyang|Sin-Gwangju
Sin-Cheongju|Sin-Ganghwa|Sin-Gongju|Sin-Jeonju|Sin-Naju|Sin-Mokpo|Sin-Yeosu|Kkotseom
Sin-Chungju|Daegang|Sin-Pyongan|Jeokto|*Pachappa|Seohaean|Sin-Hamgyeong
Sin-Goryeo|Sin-Ulsan|Sin-Gyeongju|Eunsan|Sin-Andong|Sin-Pohang|Sin-Daegu|*Aenikkaeng
Hwasan|Sin-Jinju|Sin-Geoje|Sin-Namhae|Yangyang|Sin-Tongyeong|Seoltangdo|Sin-Jeju
Nokok|Susang|Jeokdo|Sin-Silla|Gowon|Ginhaean|Eungang|Sin-Baekje|Dongan|Sin-Gaya
Daemilim|Sin-Wando|Donggot|Sin-Busan|Sin-Gangneung|Keunsup|Sin-Samcheok|Sin-Hanseong|Sin-Gimhae|Namwon|Bosan
Sin-Gaeseong|Geumsan|Sin-Jindo|Namhaean|Seobu|Sin-Heuksan|Sin-Ulleung|Ssangseom
""",
}

# ------------------------------------------------------------ province groups

GROUP_ORDER = ("american_territory canadian_territory gran_colombian_territory peruvian_territory venezuelan_guyana brazilian_guyana "
               "brazilian_territory central_american_territory australia_territory caribbean_territory mexican_territory").split()
GROUP_ADJECTIVES = "American|Canadian|Gran Colombian|Peruvian|Essequiban|Oyapockian|Brazilian|Central American|Australian|Caribbean|Mexican".split("|")

# The historical and likely colonizers. "-": the mod already has this one
# (USA, CAN, AUS, WSI, GCL, PBC, CAM, MEX).
GROUP_NAMES = {
"en": "-|-|United Colonies of New Granada|Peruvian Union|*Essequibo|Oyapock|United Provinces of Brazil|British Central America|-|-|Mexican Commonwealth",
"fr": "Fédération d'Amérique|*Nouvelle-France|Grande-Colombie|Union Péruvienne|Guyane de l'Ouest|Guyane Méridionale|France Australe|Amérique Centrale|+Terre Australe|*Antilles Françaises|*Empire du Mexique",
"es": "Estados Unidos del Norte|Canadá Español|-|-|*Guayana Esequiba|Guayana del Sur|Brasil Español|-|Austrialia|*Antillas Españolas|-",
"pt": "Estados Unidos da América do Norte|Canadá Português|Grã-Colômbia|União Peruana|Guiana Ocidental|*Guiana Brasileira|*Estado do Brasil|América Central Portuguesa|Austrália|+Antilhas|Império Mexicano",
"nl": "*Verenigde Staten van Nieuw-Nederland|Nieuw-Canada|Verenigde Provinciën van Colombia|Peruaanse Unie|*Essequibo en Demerary|Zuid-Guyana|*Nederlands-Brazilië|Midden-Amerikaanse Republiek|*Nieuw-Hollandse Unie|*Nederlandse Antillen|Mexicaanse Republiek",
"sc": "+Alba Nuadh|Dominion of New Scotland|Greater Caledonia|Caledonian Andes|Scots Guiana|Lesser Scots Guiana|Scots Brazil|Isthmian Caledonia|Scots Australia|Caledonian Indies|Scots Mexico",
"ie": "Stáit Aontaithe Éire Nua|Ceanada na nGael|Colóim na nGael|Peiriú na nGael|Guáin na nGael|Guáin Bheag|*Hy-Brasil|Meánmheiriceá|Astráil na nGael|*Montsarat|+Meicsiceo",
"ct": "+Nova Catalunya Unida|Canadà Català|Gran Tarragona|Andes Catalans|Guaiana Catalana|Petita Guaiana|Brasil Català|Amèrica Central Catalana|Austràlia Catalana|Antilles Catalanes|Mèxic Català",
"de": "+Nova Germania|Deutsch-Kanada|*Welserland|Deutsch-Peru|*Deutsch-Guayana|Klein-Guayana|*Deutsch-Brasilien|Deutsch-Mittelamerika|Deutsch-Australien|Deutsch-Westindien|Deutsch-Mexiko",
"se": "Nya Sveriges Förbund|Svenska Kanada|Svenska Colombia|Svenska Peru|*Svenska Guyana|Lilla Guyana|Svenska Brasilien|Svenska Mellanamerika|Svenska Australien|*Svenska Västindien|Svenska Mexiko",
"dk": "Dansk Amerika|Dansk Kanada|Dansk Colombia|Dansk Peru|Dansk Guyana|Lille Guyana|+Amazonas Dansk|Dansk Mellemamerika|Dansk Australien|*Dansk Vestindien|Dansk Mexico",
"no": "Stor-Vinland|Norsk Kanada|Norsk Colombia|Norsk Peru|Norsk Guyana|Vesle Guyana|Norsk Brasil|Norsk Mellom-Amerika|Norsk Australia|Norsk Karibia|Norsk Mexico",
"it": "Stati Uniti della Nuova Italia|Canada Italiano|Gran Colombia Italiana|Perù Italiano|*Guiana Toscana|Piccola Guiana|Brasile Italiano|America Centrale Italiana|+Terre Australi|Antille Italiane|+Terra del Sole",
"cu": "Kurzemes Amerika|Kurzemes Kanada|Kurzemes Kolumbija|Kurzemes Peru|Kurzemes Gvajana|Maza Gvajana|Kurzemes Brazilija|Kurzemes Vidusamerika|Kurzemes Australija|*Kurzemes Karibas|Kurzemes Meksika",
"pl": "Rzeczpospolita Amerykańska|Kanada Polska|Kolumbia Polska|Peru Polskie|Gujana Polska|Mała Gujana|Brazylia Polska|Ameryka Środkowa Polska|Ziemia Południowa Polska|+Nowa Kurlandia|+Meksyk",
"ru": "Soyuz Novoy Rossii|Russkaya Kanada|Russkaya Kolumbiya|Russkoye Peru|Russkaya Gviana|Malaya Gviana|Russkaya Braziliya|Russkaya Tsentralnaya Amerika|Russkaya Avstraliya|Russkiye Karibskiye Ostrova|Russkaya Meksika",
"zh": "=Qingqiu|Beiming|Jindi|Huaxia Bilu|Xi Liangguang|Dong Liangguang|Nan Fusang|Zhongdi|=Zhourao|Qiandao|Da Fusang",
"ja": "Shin-Nippon|=Kita Kaigan|Ogon|Andesu Renpo|Nishi-Giana|Higashi-Giana|Shin-Yamato|Chubei|*Goshu|Shin-Chishima|*Dai-Nobisupan",
"ko": "Sin-Joseon|Bukmi|Hwanggeum|Sin-Goguryeo|Seo-Gaiana|Dong-Gaiana|Sin-Daehan|Jungmi|*Hoju|Dadohae|*Mukseoga",
}

# the ones the mod already has; a regional nation of the British (en) or
# Iberian (es) culture group can step up to them
GROUP_OWN = {
"en": {"american_territory": "USA", "canadian_territory": "CAN", "australia_territory": "AUS", "caribbean_territory": "WSI"},
"es": {"gran_colombian_territory": "GCL", "peruvian_territory": "PBC", "central_american_territory": "CAM", "mexican_territory": "MEX"},
}

# ------------------------------------------------------------ New World cultures

# Forming a nation switches the country to the New World culture of its
# culture family and region (as the USA makes a country American).
#   key | name | families | culture its names come from | where
# where: colonial regions (without colonial_) and province groups; "*" is
# everywhere else; @north: north of today's Mexico; "-": nowhere, it only exists (the mod's own countries use
# these). A key the game already has is used as it is.
NEW_CULTURES = """
yankee|Yankee|en|english|maine newhampshire vermont massachusetts rhodeisland connecticut newyork jersey pennsylvania delaware ohio
dixie|Dixie|en|english|maryland virginia northcarolina southcarolina georgia florida louisiana texas
anglo_canadian|Canadian|en sc wl ie|english|canadian_territory
australian|Australian|en|english|australia_territory new_zealand
american|American|en|english|american_territory
caledonian|Caledonian|sc|scottish|*
wladfan|Wladfan|wl|welsh|*
hibernian|Hibernian|ie|irish|*
acadian|Acadian|fr|cosmopolitan_french|acadia newbrunswick newfoundland maine
quebecois|Quebecois|fr|cosmopolitan_french|lowercanada
canadien|Canadien|fr|cosmopolitan_french|canadian_territory
louisianans|Louisianan|fr|cosmopolitan_french|american_territory texas
haitian|Haitian|fr|cosmopolitan_french|hispaniola
french_creole|Creole|fr|cosmopolitan_french|*
tejano|Tejano|es|castillian|texas
californio|Californio|es|castillian|california
nuevomexicano|Nuevomexicano|es|castillian|new_mexico
mexican|Mexican|es|castillian|mexican_territory
caribeno|Caribeño|es|castillian|caribbean_territory
granadan|Granadan|es|castillian|gran_colombian_territory venezuelan_guyana
centroamericano|Central American|es|castillian|central_american_territory
peruano|Peruvian|es|castillian|peruvian_territory
chileno|Chilean|es|castillian|chile
chicano|Chicano|es ct bq|castillian|@north
platinean|Platinean|es|castillian|la_plata uruguay paraguay
criollo|Criollo|es|castillian|*
nou_catala|Neo-Catalan|ct|catalan|*
amerikanuak|Amerikanuak|bq|basque|*
nordeste|Nordestino|pt|portugese|maranhao pernambuco bahia
sudeste|Sudestino|pt|portugese|rio sao_paulo minasgerais espirito_santo
gaucho|Gaúcho|pt|portugese|riograndedosul uruguay
lusitanian|Lusitanian|pt|portugese|@north
brazilian|Brazilian|pt|portugese|brazilian_territory brazilian_guyana
luso_creole|Luso-Creole|pt|portugese|*
knickerbocker|Knickerbocker|nl|dutch|american_territory canadian_territory
antillean|Antillean|nl|dutch|caribbean_territory venezuelan_guyana brazilian_guyana
boer|Boer|nl|dutch|*
deitsch|Deitsch|de|saxon|american_territory canadian_territory
teuto_brazilian|Teuto-Brazilian|de|saxon|brazilian_territory la_plata uruguay paraguay chile
colonial_german|Colonial German|de|saxon|*
nysvensk|New Swedish|se|swedish|*
crucian|Crucian|dk|danish|caribbean_territory
nydansk|Neo-Danish|dk|danish|*
vinlander|Vinlander|no|norwegian|*
uusisuomi|New Finnish|fi|finnish|*
talian|Talian|it|venetian|brazilian_territory
cocoliche|Cocoliche|it|tuscan|la_plata uruguay paraguay
italo_american|Italo-American|it|tuscan|*
new_curonian|Curonian|cu|latvian|*
new_lithuanian|New Lithuanian|lt|lithuanian|*
polonian|Polonian|pl|polish|*
herrnhuter|Herrnhuter|cz|czech|*
new_magyar|New Magyar|hu|hungarian|*
neo_romanian|Neo-Romanian|ro|romanian|*
russian_creole|Russian Creole|ru|russian|*
new_ruthenian|New Ruthenian|ua|ruthenian|*
neo_illyrian|Neo-Illyrian|yu|croatian|*
neo_hellene|Neo-Hellene|gr|greek|*
qingqiuan|Qingqiuan|zh|wu|@north
zhourao|Zhourao|zh|chimin|australia_territory new_zealand
tusan|Tusán|zh|cantonese|peruvian_territory
huaqiao|Huaqiao|zh|cantonese|*
kaiganese|Kaiganese|ja|togoku|@north
nikkei|Nikkei|ja|togoku|*
gyopo|Gyopo|ko|korean|*
spanish_american|Spanish American|es|castillian|-
spanish_mestizo|Mestizo|es|castillian|-
portuguese_american|Portuguese American|pt|portugese|-
french_american|French American|fr|cosmopolitan_french|-
russian_american|Russian American|ru|russian|-
english_creole|English Creole|en|english|*
plantagenian|Plantagenian|fr|anglois|-
"""

# North America north of today's Mexico
NORTH_OF_MEXICO = "canadian_territory american_territory texas new_mexico california oregon alaska"

# Nations for one culture over a wide area, after the Victoria 2 mod
# Divergences of Darkness: Anglois colonists always become Plantagenians and
# may form Plantagenia. Lusitania is the Portuguese nation of Texas, as in that mod
# (a regional nation, see NAMES); grown over the lands north of Mexico it is Greater
# Lusitania, the tag that was called Lusitania before.
#   converts: this culture always takes the nation's culture, in any
#   decision of the family; who: the cultures that may form it (default:
#   the whole family)
DOD = "~/.local/share/Steam/steamapps/common/Victoria 2/mod/Divergences of Darkness Fan Fork/gfx/flags/"
SPECIALS = [
    dict(key="plantagenia", name="Plantagenia", adjective="Plantagenian", culture="plantagenian", family="fr",
         converts="anglois", who=["anglois", "plantagenian"], where="american_territory", masters="Plantagenet",
         flag=DOD + "PLA_monarchy.tga"),
    dict(key="lusitania", name="Grande Lusitânia", adjective="Lusitanian", culture="lusitanian", family="pt",
         where="@north", masters="Portuguese", flag=DOD + "LST.tga"),
]
