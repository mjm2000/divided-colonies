"""Events, effects and text of Great Awakenings. See build.py for the helpers."""

TRIGGERS = """
# country: a Christian nation of the Americas
ga_new_world_nation = {
    religion_group = christian num_of_cities = 1
    capital_scope = { dc_in_colonial_region = yes NOT = { province_group = australia_territory } }
}
# country: its people have yet to become a people of their own
ga_awakening_colony = {
    ga_new_world_nation = yes
    NOT = { has_country_flag = ga_awakened } NOT = { has_country_flag = ga_refused }
    OR = { is_colonial_nation = yes is_former_colonial_nation = yes has_country_flag = dc_regional_nation has_country_flag = dc_rev_nation }
}
# country: once a colony, whether freed by the game, by a formation or by Divided Colonies' revolution
ga_free_colony = { OR = { is_former_colonial_nation = yes has_country_flag = dc_regional_nation has_country_flag = dc_rev_nation } }
ga_north_america = { capital_scope = { OR = { province_group = american_territory province_group = canadian_territory } } }
ga_new_england = { capital_scope = { OR = { colonial_region = colonial_massachusetts colonial_region = colonial_rhodeisland colonial_region = colonial_connecticut
    colonial_region = colonial_newhampshire colonial_region = colonial_vermont colonial_region = colonial_maine } } }
ga_the_south = { capital_scope = { OR = { colonial_region = colonial_virginia colonial_region = colonial_northcarolina colonial_region = colonial_southcarolina
    colonial_region = colonial_georgia colonial_region = colonial_maryland colonial_region = colonial_florida } } }
# country or province
ga_protestant = { OR = { religion = protestant religion = reformed religion = anglican religion = hussite
    religion = baptist religion = quaker religion = methodist religion = unitarian religion = mormon } }
ga_dissenting = { OR = { religion = baptist religion = quaker religion = methodist religion = unitarian religion = mormon } }
ga_british = { OR = { culture_group = british culture_group = gaelic } }
ga_iberian = { culture_group = iberian }
ga_frontier = { OR = { colonial_region = colonial_ohio colonial_region = colonial_northcarolina colonial_region = colonial_georgia colonial_region = colonial_virginia
    colonial_region = colonial_vermont colonial_region = colonial_northwest_territory colonial_region = colonial_louisiana } }
"""

EFFECTS = """
ga_add_identity = {
    change_variable = { which = ga_identity value = $amount$ }
    if = { limit = { check_variable = { which = ga_identity value = 100 } } set_variable = { which = ga_identity value = 100 } }
    ga_update_identity = yes
}
ga_clear_identity_tiers = {
    remove_country_modifier = ga_identity_1 remove_country_modifier = ga_identity_2 remove_country_modifier = ga_identity_3
}
# liberty desire follows identity
ga_update_identity = {
    if = { limit = { check_variable = { which = ga_identity value = 75 } }
        if = { limit = { NOT = { has_country_modifier = ga_identity_3 } } ga_clear_identity_tiers = yes add_country_modifier = { name = ga_identity_3 duration = -1 } } }
    else_if = { limit = { check_variable = { which = ga_identity value = 50 } }
        if = { limit = { NOT = { has_country_modifier = ga_identity_2 } } ga_clear_identity_tiers = yes add_country_modifier = { name = ga_identity_2 duration = -1 } } }
    else_if = { limit = { check_variable = { which = ga_identity value = 25 } }
        if = { limit = { NOT = { has_country_modifier = ga_identity_1 } } ga_clear_identity_tiers = yes add_country_modifier = { name = ga_identity_1 duration = -1 } } }
}
# province: a dissenting congregation gathers here
ga_gather = {
    owner = { if = { limit = { NOT = { is_religion_enabled = $faith$ } } enable_religion = $faith$ } }
    change_religion = $faith$
    add_province_modifier = { name = ga_congregation duration = 7300 }
}
# Divided Colonies has two ways for a colony to change culture: provinces drift
# after 20 years (dc_culture.1, flag dc_settled) and the nation itself can change
# in a random event (random_event.2, blocked by rejected_new_colonial_culture).
# Both wait until the colony has had its awakening.
ga_hold_culture = {
    every_owned_province = { limit = { has_province_flag = dc_settled } clr_province_flag = dc_settled }
    if = { limit = { NOT = { has_country_flag = rejected_new_colonial_culture } } set_country_flag = rejected_new_colonial_culture set_country_flag = ga_holding_culture }
}
ga_release_culture = {
    if = { limit = { has_country_flag = ga_holding_culture } clr_country_flag = ga_holding_culture clr_country_flag = rejected_new_colonial_culture }
}
"""

OPINIONS = """
ga_opinion_expelled_jesuits = { opinion = -50 yearly_decay = 2 }
ga_opinion_sheltered_jesuits = { opinion = 25 yearly_decay = 1 }
"""

Y = GA_YEARS     # years per pulse: 1, more only in test builds
def _spread(f, chance, where, cap_old, cap_new, boost=""):
    """yearly: faith f moves to one more province of a country that has it"""
    chance = min(60, chance * Y)
    return f"""
    if = {{ limit = {{ is_religion_enabled = {f} any_owned_province = {{ religion = {f} }}
            OR = {{ AND = {{ ga_new_world_nation = yes NOT = {{ num_of_owned_provinces_with = {{ value = {cap_new} religion = {f} }} }} }}
                    NOT = {{ num_of_owned_provinces_with = {{ value = {cap_old} religion = {f} }} }} }} }}
        random_list = {{
            {chance} = {{ modifier = {{ factor = 0.3 has_country_modifier = ga_conventicle_act }} modifier = {{ factor = 1.5 has_country_modifier = ga_toleration }}
                modifier = {{ factor = 2 ga_new_world_nation = yes }} modifier = {{ factor = 1.5 religion = {f} }} {boost}
                random_owned_province = {{ limit = {{ is_city = yes ga_protestant = yes ga_dissenting = no is_capital = no NOT = {{ has_province_modifier = ga_congregation }} {where} }} ga_gather = {{ faith = {f} }} }} }}
            {100 - chance} = {{ }}
        }} }}"""

NEAR = "any_neighbor_province = {{ religion = {0} owned_by = ROOT }}"
REVIVAL = "modifier = { factor = 2 has_country_modifier = ga_new_light } modifier = { factor = 2 has_country_modifier = ga_camp_meetings }"
CORE = f"""
# every Christian country, every year: colonial identity, culture and the spread of dissent
country_event = {{ id = ga_core.1 title = ga_core.t desc = ga_core.t picture = RELIGION_eventPicture hidden = yes is_triggered_only = yes
    trigger = {{ religion_group = christian }}
    immediate = {{
        if = {{ limit = {{ ga_awakening_colony = yes }}
            ga_hold_culture = yes
            change_variable = {{ which = ga_identity value = {0.25 * Y:g} }}
            if = {{ limit = {{ liberty_desire = 50 }} change_variable = {{ which = ga_identity value = {0.3 * Y:g} }} }}
            if = {{ limit = {{ any_owned_province = {{ OR = {{ has_province_modifier = ga_revival has_province_modifier = ga_congregation }} }} }} change_variable = {{ which = ga_identity value = {0.2 * Y:g} }} }}
            if = {{ limit = {{ is_colonial_nation = yes colonial_parent = {{ NOT = {{ religion = ROOT }} }} }} change_variable = {{ which = ga_identity value = {0.2 * Y:g} }} }}
            if = {{ limit = {{ is_year = 1775 }} change_variable = {{ which = ga_identity value = {6 * Y} }} }}
            if = {{ limit = {{ is_colonial_nation = no is_subject = no }} change_variable = {{ which = ga_identity value = 25 }} }}
            ga_add_identity = {{ amount = 0 }}
            if = {{ limit = {{ check_variable = {{ which = ga_identity value = 100 }} }} country_event = {{ id = ga_identity.1 }} }}
        }}
        else = {{ ga_release_culture = yes }}
        if = {{ limit = {{ has_country_flag = ga_awakened }}
            # the new culture follows the revival first, then the rest of the land
            random = {{ chance = 60 random_list = {{
                70 = {{ random_owned_province = {{ limit = {{ is_city = yes dc_wrong_new_world_culture = yes OR = {{ ga_dissenting = yes has_province_modifier = ga_revival has_province_modifier = ga_mission_ruins }} }} dc_set_new_world_culture = yes }} }}
                30 = {{ random_owned_province = {{ limit = {{ is_city = yes dc_wrong_new_world_culture = yes }} dc_set_new_world_culture = yes }} }}
            }} }}
        }}
        if = {{ limit = {{ ga_protestant = yes OR = {{ ga_british = yes ga_new_world_nation = yes primary_culture = dutch }} }}
            {_spread("quaker", 4, "OR = { development = 14 colonial_region = colonial_pennsylvania colonial_region = colonial_delaware colonial_region = colonial_jersey }", 4, 5)}
            {_spread("baptist", 4, "OR = { " + NEAR.format("baptist") + " development = 15 ga_frontier = yes }", 5, 12, REVIVAL)}
            {_spread("methodist", 5, "OR = { " + NEAR.format("methodist") + " development = 12 ga_frontier = yes }", 7, 12, REVIVAL)}
            {_spread("unitarian", 2, "development = 14", 2, 3)}
            {_spread("mormon", 6, "OR = { " + NEAR.format("mormon") + " NOT = { development = 8 } }", 1, 6)}
        }}
    }}
    option = {{ name = ga_core.t }}
}}
"""

ANGLICAN_ASPECTS = """
ga_spg_aspect = { sprite = "GFX_spread_the_book_of_common_prayer" cost = 100
    potential = { any_subject_country = { is_colonial_nation_of = ROOT } }
    trigger = { NOT = { any_subject_country = { is_colonial_nation_of = ROOT has_country_modifier = ga_spg } } }
    effect = { custom_tooltip = ga_spg_aspect_tt hidden_effect = { every_subject_country = { limit = { is_colonial_nation_of = ROOT ga_protestant = yes } add_country_modifier = { name = ga_spg duration = 5475 } } } }
    ai_will_do = { factor = 4 } }
ga_colonial_bishop_aspect = { sprite = "GFX_icons_of_the_church_icon" cost = 150
    potential = { is_year = 1660 any_subject_country = { is_colonial_nation_of = ROOT } }
    trigger = { any_subject_country = { is_colonial_nation_of = ROOT religion = anglican NOT = { has_country_modifier = ga_colonial_bishop } } }
    effect = { custom_tooltip = ga_colonial_bishop_aspect_tt add_mercantilism = 2 hidden_effect = { every_subject_country = { limit = { is_colonial_nation_of = ROOT ga_protestant = yes } country_event = { id = ga_anglican.3 } } } }
    ai_will_do = { factor = 0 } }
ga_comprehension_aspect = { sprite = "GFX_progress_of_the_supreme_governor_icon" cost = 150
    potential = { is_year = 1600 } trigger = { NOT = { has_country_modifier = ga_comprehension } NOT = { has_country_modifier = ga_conventicle_act } }
    effect = { add_country_modifier = { name = ga_comprehension duration = 5475 } }
    ai_will_do = { factor = 3 modifier = { factor = 3 NOT = { religious_unity = 0.8 } } } }
"""

def decisions(FAITHS, loc):
    s = """country_decisions = {
    ga_identity_status = { color = { 110 130 190 }
        potential = { ai = no ga_awakening_colony = yes } allow = { check_variable = { which = ga_identity value = 100 } }
        effect = { country_event = { id = ga_identity.1 } } ai_will_do = { factor = 0 } }
    """
    loc("ga_identity_status_title", "Colonial Identity: [Root.ga_identity.GetValue] of 100")
    loc("ga_identity_status_desc", "Revivals, colleges, martyrs and quarrels with the mother country all teach our people that they are not quite who their grandparents were. As identity grows so does liberty desire, and at 100 a new people comes to know itself.")
    for f, d in FAITHS.items():
        s += f"""ga_adopt_{f} = {{ major = yes color = {{ 110 130 190 }}
        potential = {{ religion_group = christian NOT = {{ religion = {f} }} is_religion_enabled = {f} dominant_religion = {f} OR = {{ ai = no ga_new_world_nation = yes }} NOT = {{ tag = PAP }} }}
        allow = {{ is_at_war = no stability = 0 dominant_religion = {f} }}
        effect = {{ change_religion = {f} add_stability = -1 add_country_modifier = {{ name = conversion_zeal duration = 3650 }} {{IDENT}} }}
        ai_will_do = {{ factor = 1 }} }} """
        loc(f"ga_adopt_{f}_title", f"Embrace the {d['name']} Faith")
        loc(f"ga_adopt_{f}_desc", f"Most of our people already worship as {d['name']}s. Our government could join them.")
    loc("ga_adopt_id_tt", "If we are a colony, Colonial Identity rises by §Y10§!.")
    s = s.replace("{IDENT}", "custom_tooltip = ga_adopt_id_tt hidden_effect = { if = { limit = { ga_awakening_colony = yes } ga_add_identity = { amount = 10 } } }")
    return s + "}"


def fill(ev, ident, mod, pmod, plant, loc):
    from build_events import reformation, dissent, revival, anglican, jesuit, second, identity
    H = dict(ev=ev, ident=ident, mod=mod, pmod=pmod, plant=plant, loc=loc)
    for part in (reformation, dissent, revival, anglican, jesuit, second, identity): part(**H)
    loc("ga_spg_aspect", "§YSociety for the Propagation of the Gospel§!")
    loc("desc_ga_spg_aspect", "Send missionaries, libraries and schoolmasters to the parishes of our colonies.")
    loc("ga_spg_aspect_tt", "Every Protestant colonial nation of ours gets §Y+1%§! Missionary Strength and §G-3%§! Liberty Desire for §Y15 years§!.")
    loc("ga_colonial_bishop_aspect", "§YConsecrate a Colonial Bishop§!")
    loc("desc_ga_colonial_bishop_aspect", "Our colonists must cross an ocean to be confirmed or ordained. A resident bishop would bind them to the Church. Dissenters will see a tyrant in lawn sleeves.")
    loc("ga_colonial_bishop_aspect_tt", "A bishop sails for our colonies. Dissenting colonists will be §Routraged§!.")
    loc("ga_comprehension_aspect", "§YAct of Comprehension§!")
    loc("desc_ga_comprehension_aspect", "Loosen the articles and ceremonies so that moderate dissenters can return to the parish church.")
    for a in ("ga_spg_aspect", "ga_colonial_bishop_aspect", "ga_comprehension_aspect"): loc(a + "_modifier", "Church Aspect")

W = "dc_wrong_new_world_culture = yes"
PROBE = [
    "hidden_effect = { dc_set_new_world_primary_culture = yes }",
    "hidden_effect = { capital_scope = { area = { limit = { owned_by = ROOT is_city = yes " + W + " } dc_set_new_world_culture = yes } } }",
    "hidden_effect = { capital_scope = { area = { limit = { owned_by = ROOT } add_base_tax = 0 } } }",
    "hidden_effect = { every_owned_province = { limit = { is_city = yes " + W + " has_province_modifier = ga_revival } dc_set_new_world_culture = yes } }",
    "hidden_effect = { every_owned_province = { limit = { is_city = yes " + W + " } add_base_tax = 0 } }",
    "hidden_effect = { set_country_flag = ga_probe ga_release_culture = yes ga_clear_identity_tiers = yes }",
    "if = { limit = { is_colonial_nation = yes } add_liberty_desire = 1 colonial_parent = { country_event = { id = ga_identity.2 days = 30 } } }",
]
