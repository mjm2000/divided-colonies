"""console scripts: ga1 = set up colonies, ga2/ga3 = fire every event, ga9 = report"""
import re, pathlib
h = pathlib.Path(__file__).parent
ev = {p.stem: re.findall(r"^\tid = (\S+)", p.read_text("cp1252"), re.M) for p in pathlib.Path("/tmp/claude-1000/s/048013307914/scratchpad/gabuild/great_awakenings/events").glob("ga_*.txt")}
NA = "966 968 2561 967 2010 956 954 955 957 2639 962 965 958 959 960 961 950 952 2550 953 937 2544 2545 936 932 933 929 2537 946 947 948 2525".split()
LA = "852 850 848 809 811 808 775 776 2855 787 784 780 782".split()
own = lambda P, tag, c, r: "".join(f"{p} = {{ cede_province = {tag} add_core = {tag} change_culture = {c} change_religion = {r} add_base_tax = 2 add_base_production = 3 }}\n" for p in P)
w = lambda n, s: (h / n).write_text(s)
w("ga1.txt", 'log = "GAX setup"\n' + own(NA, "ENG", "english", "anglican") + own(LA, "CAS", "castillian", "catholic") +
  "ENG = { enable_religion = protestant enable_religion = reformed enable_religion = anglican change_religion = anglican every_owned_province = { limit = { continent = europe } change_religion = anglican } }\nCAS = { change_religion = catholic }\n")
sc = lambda who, eff: f"every_country = {{ limit = {{ {who} }} {eff} }}\n"
COL = "is_colonial_nation = yes"
fire = lambda ids: " ".join(f"country_event = {{ id = {i} }}" for i in ids)
prot = [i for k in ("ga_revival", "ga_second") for i in ev[k]] + ["ga_anglican.3", "ga_anglican.5", "ga_anglican.6", "ga_anglican.8"] + [f"ga_dissent.{i}" for i in (3, 4, 5, 6, 10, 12)]
home = [f"ga_dissent.{i}" for i in (1, 2, 9, 11)] + ["ga_anglican.1", "ga_anglican.2", "ga_anglican.4", "ga_anglican.7"] + ["ga_reform.21", "ga_reform.25"]
w("ga2.txt", 'log = "GAX fire british"\n' + sc(COL + " religion = anglican", fire(prot)) + f"ENG = {{ {fire(home)} }}\n")
w("ga3.txt", 'log = "GAX fire latin"\n' + sc(COL + " religion = catholic", fire([f"ga_jesuit.{i}" for i in (1, 2, 3, 5, 6)])) + f"CAS = {{ {fire(['ga_jesuit.4'])} }}\nPAP = {{ {fire(['ga_jesuit.7'])} }}\nPRU = {{ {fire(['ga_jesuit.8'])} }}\nRUS = {{ {fire(['ga_jesuit.8'])} }}\n")
w("ga4.txt", 'log = "GAX awaken"\n' + sc(COL, "ga_add_identity = { amount = 100 }"))
rep = sc(COL, 'log = "GAX R [This.GetName] id [This.ga_identity.GetValue] culture [This.Culture.GetName] rel [This.Religion.GetName]"')
for f in ("baptist", "quaker", "methodist", "unitarian", "mormon"):
    rep += f'every_province = {{ limit = {{ religion = {f} }} log = "GAX P {f} [This.GetName] [This.Culture.GetName] / [This.Owner.GetName]" }}\n'
for fl in ("ga_awakened", "ga_holding_culture", "rejected_new_colonial_culture"): rep += sc(f"has_country_flag = {fl}", f'log = "GAX F {fl} [This.GetName]"')
for gf in ("ga_first_awakening", "ga_second_awakening", "ga_jesuits_expelled"): rep += f'if = {{ limit = {{ has_global_flag = {gf} }} log = "GAX G {gf}" }}\n'
w("ga9.txt", 'log = "GAX report"\n' + rep)
print({k: len(v) for k, v in ev.items()})
