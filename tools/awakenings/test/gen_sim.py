"""ga_sim: colonies founded 1520/1610, then the yearly pulses for every decade"""
t=open('ga1.txt').read().split('\n'); la=[l for l in t if 'CAS' in l]; en=[l for l in t if 'ENG' in l]
open('gaS1.txt','w').write('log = "GAX setup latin"\n'+'\n'.join(la)+'\nenable_religion = protestant\nenable_religion = reformed\n')
open('gaS2.txt','w').write('log = "GAX setup english"\n'+'\n'.join(en)+'\n')
y='every_country = { limit = { religion_group = christian } country_event = { id = ga_core.1 } country_event = { id = ga_core.2 } }\nFRA = { country_event = { id = ga_core.3 days = 1 } }\n'
open('gaY.txt','w').write('log = "GAX pulse"\n'+y)
open('gaT.txt','w').write('FRA = { country_event = { id = ga_core.3 days = 2 } }\n')
