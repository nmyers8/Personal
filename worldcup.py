# ****************************************************** WORK IN PROGRESS **************************************************************
#
# Currently able to sort any official FIFA country into groups for the World Cup based on FIFA's real life constraints used for World
# Cup Draws. Only 32 countries can be chosen (the number of teams who participated in the 2022 World Cup), and they must be chosen 
# based on how many teams FIFA allowed to qualify for the 2022 World Cup from each Federation. For example, the user must select 13 
# UEFA teams, 5 CAF teams, etc. Countries are at first sorted into four pots; the host team is the first team sorted into pot 1, and 
# the remaining teams are sorted into pots based on their official FIFA World Ranking. 
# 
# On rare occasions a team is unable to be sorted; should this happen it is printed to the terminal.
#
# FIFA's draw constraints are as follows:
#   1. There must be only one team from each pot per group.
#   2. The host nation (in 2022, Qatar) is always drawn out of pot 1 into Group A
#   3. There must be at least one team from UEFA per group, but no more than two
#   4. All other federations are not allowed more than one team per group. 
#
# Future features of this project will include
#   1. The user will be able to choose whether to sort 16, 32, or 48 teams into groups.
#   2. The user will be able to choose whether or not to use the FIFA World Rankings for the Men's teams or the Women's teams. 
#       2a. Should the Men's teams be chosen, Men's qualifying and draw restrictions will be used, and should the Women's teams be 
#           chosen, Women's qualifying and draw restrictions will be used.
#
# Signed: Nick Myers

import random
from enum import Enum
from collections import defaultdict

class Federation(Enum):
    AFC = "AFC"
    CAF = "CAF"
    CONCACAF = "CONCACAF"
    CONMEBOL = "CONMEBOL"
    OFC = "OFC"
    UEFA = "UEFA"

class Country:
    def __init__(self, federation: Federation, ranking: int, host: bool, name: str, pot: int):
        if not isinstance(federation, Federation):
            raise ValueError(f"Invalid federation: {federation}")
        self.federation = federation
        self.ranking = ranking
        self.host = host
        self.name = name
        self.pot = pot
    
    def set_pot(self, pot_num: int):
        self.pot = pot_num
    
    def make_host(self):
        self.host = True
        
countries = {
    "argentina": Country(Federation.CONMEBOL, 2, False, "Argentina", 1),
    "spain": Country(Federation.UEFA, 1, False, "Spain", 1),
    "france": Country(Federation.UEFA, 3, False, "France", 1),
    "england": Country(Federation.UEFA, 4, False, "England", 1),
    "brazil": Country(Federation.CONMEBOL, 7, False, "Brazil", 1),
    "portugal": Country(Federation.UEFA, 5, False, "Portugal", 1),
    "netherlands": Country(Federation.UEFA, 6, False, "Netherlands", 1),
    "belgium": Country(Federation.UEFA, 8, False, "Belgium", 1),
    "germany": Country(Federation.UEFA, 10, False, "Germany", 1),
    "croatia": Country(Federation.UEFA, 11, False, "Croatia", 1),
    "italy": Country(Federation.UEFA, 9, False, "Italy", 1),
    "morocco": Country(Federation.CAF, 12, False, "Morocco", 1),
    "mexico": Country(Federation.CONCACAF, 14, False, "Mexico", 1),
    "colombia": Country(Federation.CONMEBOL, 13, False, "Colombia", 1),
    "usa": Country(Federation.CONCACAF, 16, False, "United States", 1),
    "uruguay": Country(Federation.CONMEBOL, 15, False, "Uruguay", 1),
    "japan": Country(Federation.AFC, 19, False, "Japan", 1),
    "senegal": Country(Federation.CAF, 18, False, "Senegal", 1),
    "switzerland": Country(Federation.UEFA, 17, False, "Switzerland", 1),
    "ir iran": Country(Federation.AFC, 21, False, "Iran", 1),
    "denmark": Country(Federation.UEFA, 20, False, "Denmark", 1),
    "austria": Country(Federation.UEFA, 24, False, "Austria", 1),
    "korea republic": Country(Federation.AFC, 22, False, "South Korea", 1),
    "australia": Country(Federation.AFC, 25, False, "Australia", 1),
    "ecuador": Country(Federation.CONMEBOL, 23, False, "Ecuador", 1),
    "ukraine": Country(Federation.UEFA, 27, False, "Ukraine", 1),
    "turkiye": Country(Federation.UEFA, 26, False, "Turkey", 1),
    "canada": Country(Federation.CONCACAF, 28, False, "Canada", 1),
    "sweden": Country(Federation.UEFA, 40, False, "Sweden", 1),
    "panama": Country(Federation.CONCACAF, 31, False, "Panama", 1),
    "wales": Country(Federation.UEFA, 34, False, "Wales", 1),
    "serbia": Country(Federation.UEFA, 36, False, "Serbia", 1),
    "norway": Country(Federation.UEFA, 29, False, "Norway", 1),
    "egypt": Country(Federation.CAF, 32, False, "Egypt", 1),
    "russia": Country(Federation.UEFA, 30, False, "Russia", 1),
    "algeria": Country(Federation.CAF, 35, False, "Algeria", 1),
    "poland": Country(Federation.UEFA, 33, False, "Poland", 1),
    "hungary": Country(Federation.UEFA, 37, False, "Hungary", 1),
    "greece": Country(Federation.UEFA, 48, False, "Greece", 1),
    "costa rica": Country(Federation.CONCACAF, 45, False, "Costa Rica", 1),
    "czechia": Country(Federation.UEFA, 44, False, "Czechia", 1),
    "peru": Country(Federation.CONMEBOL, 49, False, "Peru", 1),
    "paraguay": Country(Federation.CONMEBOL, 39, False, "Paraguay", 1),
    "nigeria": Country(Federation.CAF, 41, False, "Nigeria", 1),
    "cote d'ivoire": Country(Federation.CAF, 42, False, "Ivory Coast", 1),
    "venezuela": Country(Federation.CONMEBOL, 50, False, "Venezuela", 1),
    "scotland": Country(Federation.UEFA, 38, False, "Scotland", 1),
    "romania": Country(Federation.UEFA, 47, False, "Romania", 1),
    "tunisia": Country(Federation.CAF, 43, False, "Tunisia", 1),
    "slovenia": Country(Federation.UEFA, 51, False, "Slovenia", 1),
    "cameroon": Country(Federation.CAF, 54, False, "Cameroon", 1),
    "slovakia": Country(Federation.UEFA, 46, False, "Slovakia", 1),
    "qatar": Country(Federation.AFC, 52, False, "Qatar", 1),
    "mali": Country(Federation.CAF, 53, False, "Mali", 1),
    "uzbekistan": Country(Federation.AFC, 55, False, "Uzbekistan", 1),
    "south africa": Country(Federation.CAF, 59, False, "South Africa", 1),
    "chile": Country(Federation.CONMEBOL, 56, False, "Chile", 1),
    "iraq": Country(Federation.AFC, 57, False, "Iraq", 1),
    "saudi arabia": Country(Federation.AFC, 58, False, "Saudi Arabia", 1),
    "republic of ireland": Country(Federation.UEFA, 62, False, "Ireland", 1),
    "congo dr": Country(Federation.CAF, 60, False, "Congo DR", 1),
    "north macedonia": Country(Federation.UEFA, 65, False, "North Macedonia", 1),
    "burkina faso": Country(Federation.CAF, 63, False, "Burkina Faso", 1),
    "jordan": Country(Federation.AFC, 66, False, "Jordan", 1),
    "united arab emirates": Country(Federation.AFC, 67, False, "United Arab Emirates", 1),
    "honduras": Country(Federation.CONCACAF, 64, False, "Honduras", 1),
    "georgia": Country(Federation.UEFA, 70, False, "Georgia", 1),
    "albania": Country(Federation.UEFA, 61, False, "Albania", 1),
    "finland": Country(Federation.UEFA, 72, False, "Finland", 1),
    "jamaica": Country(Federation.CONCACAF, 68, False, "Jamaica", 1),
    "northern ireland": Country(Federation.UEFA, 69, False, "Northern Ireland", 1),
    "bosnia and herzegovina": Country(Federation.UEFA, 75, False, "Bosnia and Herzegovina", 1),
    "cabo verde": Country(Federation.CAF, 71, False, "Cape Verde", 1),
    "iceland": Country(Federation.UEFA, 74, False, "Iceland", 1),
    "israel": Country(Federation.UEFA, 78, False, "Israel", 1),
    "ghana": Country(Federation.CAF, 73, False, "Ghana", 1),
    "montenegro": Country(Federation.UEFA, 81, False, "Montenegro", 1),
    "bolivia": Country(Federation.CONMEBOL, 76, False, "Bolivia", 1),
    "oman": Country(Federation.AFC, 79, False, "Oman", 1),
    "gabon": Country(Federation.CAF, 77, False, "Gabon", 1),
    "guinea": Country(Federation.CAF, 80, False, "Guinea", 1),
    "new zealand": Country(Federation.OFC, 85, False, "New Zealand", 1),
    "zambia": Country(Federation.CAF, 87, False, "Zambia", 1),
    "bulgaria": Country(Federation.UEFA, 91, False, "Bulgaria", 1),
    "angola": Country(Federation.CAF, 89, False, "Angola", 1),
    "curacao": Country(Federation.CONCACAF, 82, False, "Curacao", 1),
    "el salvador": Country(Federation.CONCACAF, 94, False, "El Salvador", 1),
    "uganda": Country(Federation.CAF, 83, False, "Uganda", 1),
    "bahrain": Country(Federation.AFC, 90, False, "Bahrain", 1),
    "haiti": Country(Federation.CONCACAF, 88, False, "Haiti", 1),
    "syria": Country(Federation.AFC, 86, False, "Syria", 1),
    "luxembourg": Country(Federation.UEFA, 97, False, "Luxembourg", 1),
    "equatorial guinea": Country(Federation.CAF, 99, False, "Equatorial Guinea", 1),
    "china pr": Country(Federation.AFC, 93, False, "China", 1),
    "kosovo": Country(Federation.UEFA, 84, False, "Kosovo", 1),
    "benin": Country(Federation.CAF, 92, False, "Benin", 1),
    "belarus": Country(Federation.UEFA, 103, False, "Belarus", 1),
    "palestine": Country(Federation.AFC, 98, False, "Palestine", 1),
    "mozambique": Country(Federation.CAF, 101, False, "Mozambique", 1),
    "guatemala": Country(Federation.CONCACAF, 95, False, "Guatemala", 1),
    "thailand": Country(Federation.AFC, 96, False, "Thailand", 1),
    "trinidad and tobago": Country(Federation.CONCACAF, 100, False, "Trinidad and Tobago", 1),
    "armenia": Country(Federation.UEFA, 104, False, "Armenia", 1),
    "tajikistan": Country(Federation.AFC, 102, False, "Tajikistan", 1),
    "comoros": Country(Federation.CAF, 112, False, "Comoros", 1),
    "kyrgyz republic": Country(Federation.AFC, 105, False, "Kyrgyzstan", 1),
    "tanzania": Country(Federation.CAF, 107, False, "Tanzania", 1),
    "madagascar": Country(Federation.CAF, 106, False, "Madagascar", 1),
    "namibia": Country(Federation.CAF, 116, False, "Namibia", 1),
    "mauritania": Country(Federation.CAF, 113, False, "Mauritania", 1),
    "kenya": Country(Federation.CAF, 109, False, "Kenya", 1),
    "libya": Country(Federation.CAF, 114, False, "Libya", 1),
    "lebanon": Country(Federation.AFC, 110, False, "Lebanon", 1),
    "vietnam": Country(Federation.AFC, 111, False, "Vietnam", 1),
    "the gambia": Country(Federation.CAF, 117, False, "The Gambia", 1),
    "sudan": Country(Federation.CAF, 119, False, "Sudan", 1),
    "niger": Country(Federation.CAF, 108, False, "Niger", 1),
    "kazakhstan": Country(Federation.UEFA, 115, False, "Kazakhstan", 1),
    "indonesia": Country(Federation.AFC, 122, False, "Indonesia", 1),
    "togo": Country(Federation.CAF, 124, False, "Togo", 1),
    "korea dpr": Country(Federation.AFC, 120, False, "North Korea", 1),
    "sierra leone": Country(Federation.CAF, 121, False, "Sierra Leone", 1),
    "malaysia": Country(Federation.AFC, 118, False, "Malaysia", 1),
    "azerbaijan": Country(Federation.UEFA, 123, False, "Azerbaijan", 1),
    "zimbabwe": Country(Federation.CAF, 129, False, "Zimbabwe", 1),
    "malawi": Country(Federation.CAF, 128, False, "Malawi", 1),
    "rwanda": Country(Federation.CAF, 131, False, "Rwanda", 1),
    "estonia": Country(Federation.UEFA, 130, False, "Estonia", 1),
    "cyprus": Country(Federation.UEFA, 125, False, "Cyprus", 1),
    "guinea-bissau": Country(Federation.CAF, 132, False, "Guinea-Bissau", 1),
    "suriname": Country(Federation.CONCACAF, 126, False, "Suriname", 1),
    "nicaragua": Country(Federation.CONCACAF, 133, False, "Nicaragua", 1),
    "congo": Country(Federation.CAF, 134, False, "Congo", 1),
    "india": Country(Federation.AFC, 136, False, "India", 1),
    "kuwait": Country(Federation.AFC, 135, False, "Kuwait", 1),
    "latvia": Country(Federation.UEFA, 139, False, "Latvia", 1),
    "faroe islands": Country(Federation.UEFA, 127, False, "Faroe Islands", 1),
    "turkmenistan": Country(Federation.AFC, 142, False, "Turkmenistan", 1),
    "botswana": Country(Federation.CAF, 137, False, "Botswana", 1),
    "central african republic": Country(Federation.CAF, 140, False, "Central African Republic", 1),
    "burundi": Country(Federation.CAF, 145, False, "Burundi", 1),
    "dominican republic": Country(Federation.CONCACAF, 143, False, "Dominican Republic", 1),
    "philippines": Country(Federation.AFC, 141, False, "Philippines", 1),
    "liberia": Country(Federation.CAF, 138, False, "Liberia", 1),
    "lithuania": Country(Federation.UEFA, 146, False, "Lithuania", 1),
    "hong kong, china": Country(Federation.AFC, 148, False, "Hong Kong", 1),
    "ethiopia": Country(Federation.CAF, 147, False, "Ethipoia", 1),
    "solomon islands": Country(Federation.OFC, 149, False, "Solomon Islands", 1),
    "st kitts and nevis": Country(Federation.CONCACAF, 151, False, "St. Kitts and Nevis", 1),
    "new caledonia": Country(Federation.OFC, 150, False, "New Caledonia", 1),
    "guyana": Country(Federation.CONCACAF, 153, False, "Guyana", 1),
    "fiji": Country(Federation.OFC, 154, False, "Fiji", 1),
    "lesotho": Country(Federation.CAF, 144, False, "Lesotho", 1),
    "yemen": Country(Federation.AFC, 152, False, "Yemen", 1),
    "puerto rico": Country(Federation.CONCACAF, 157, False, "Puerto Rico", 1),
    "moldova": Country(Federation.UEFA, 156, False, "Moldova", 1),
    "tahiti": Country(Federation.OFC, 158, False, "Tahiti", 1),
    "singapore": Country(Federation.AFC, 155, False, "Singapore", 1),
    "eswatini": Country(Federation.CAF, 159, False, "Eswatini", 1),
    "myanmar": Country(Federation.AFC, 163, False, "Myanmar", 1),
    "afghanistan": Country(Federation.AFC, 162, False, "Afghanistan", 1),
    "antigua and barbuda": Country(Federation.CONCACAF, 160, False, "Antigua and Barbuda", 1),
    "vanuatu": Country(Federation.OFC, 161, False, "Vanuatu", 1),
    "st lucia": Country(Federation.CONCACAF, 164, False, "St Lucia", 1),
    "bermuda": Country(Federation.CONCACAF, 168, False, "Bermuda", 1),
    "malta": Country(Federation.UEFA, 166, False, "Malta", 1),
    "cuba": Country(Federation.CONCACAF, 169, False, "Cuba", 1),
    "grenada": Country(Federation.CONCACAF, 165, False, "Grenada", 1),
    "south sudan": Country(Federation.CAF, 167, False, "South Sudan", 1),
    "papua new guinea": Country(Federation.OFC, 170, False, "Papua New Guinea", 1),
    "maldives": Country(Federation.AFC, 173, False, "Maldives", 1),
    "st vincent and the grenadines": Country(Federation.CONCACAF, 171, False, "St. Vincent", 1),
    "chinese taipei": Country(Federation.AFC, 174, False, "Taiwan", 1),
    "andorra": Country(Federation.UEFA, 172, False, "Andorra", 1),
    "chad": Country(Federation.CAF, 178, False, "Chad", 1),
    "nepal": Country(Federation.AFC, 180, False, "Nepal", 1),
    "barbados": Country(Federation.CONCACAF, 175, False, "Barbados", 1),
    "montserrat": Country(Federation.CONCACAF, 176, False, "Montserrat", 1),
    "mauritius": Country(Federation.CAF, 177, False, "Mauritius", 1),
    "cambodia": Country(Federation.AFC, 179, False, "Cambodia", 1),
    "belize": Country(Federation.CONCACAF, 181, False, "Belize", 1),
    "dominica": Country(Federation.CONCACAF, 182, False, "Dominica", 1),
    "brunei darussalam": Country(Federation.AFC, 185, False, "Brunei", 1),
    "bangladesh": Country(Federation.AFC, 183, False, "bangladesh", 1),
    "laos": Country(Federation.AFC, 188, False, "Laos", 1),
    "bhutan": Country(Federation.AFC, 189, False, "Bhutan", 1),
    "american samoa": Country(Federation.OFC, 184, False, "American Samoa", 1),
    "mongolia": Country(Federation.AFC, 186, False, "Mongolia", 1),
    "cook islands": Country(Federation.OFC, 187, False, "Cook Islands", 1),
    "samoa": Country(Federation.OFC, 190, False, "Samoa", 1),
    "macau": Country(Federation.AFC, 192, False, "Macau", 1),
    "aruba": Country(Federation.CONCACAF, 194, False, "Aruba", 1),
    "djibouti": Country(Federation.CAF, 196, False, "Djibouti", 1),
    "timor-leste": Country(Federation.AFC, 197, False, "Timor-Leste", 1),
    "sao tome and principe": Country(Federation.CAF, 191, False, "Sao Tome and Principe", 1),
    "cayman islands": Country(Federation.CONCACAF, 195, False, "Cayman Islands", 1),
    "sri lanka": Country(Federation.AFC, 193, False, "Sri Lanka", 1),
    "tonga": Country(Federation.OFC, 199, False, "Tonga", 1),
    "pakistan": Country(Federation.AFC, 198, False, "Pakistan", 1),
    "gibraltar": Country(Federation.UEFA, 200, False, "Gibraltar", 1),
    "somalia": Country(Federation.CAF, 202, False, "Somalia", 1),
    "guam": Country(Federation.AFC, 201, False, "Guam", 1),
    "seychelles": Country(Federation.CAF, 204, False, "Seychelles", 1),
    "liechtenstein": Country(Federation.UEFA, 206, False, "Liechtenstein", 1),
    "bahamas": Country(Federation.CONCACAF, 203, False, "Bahamas", 1),
    "turks and caicos islands": Country(Federation.CONCACAF, 205, False, "Turks and Caicos", 1),
    "us virgin islands": Country(Federation.CONCACAF, 207, False, "US Virgin Islands", 1),
    "british virgin islands": Country(Federation.CONCACAF, 208, False, "British Virgin Islands", 1),
    "anguilla": Country(Federation.CONCACAF, 209, False, "Anguilla", 1),
    "san marino": Country(Federation.UEFA, 210, False, "San Marino", 1),
    "eritrea": Country(Federation.CAF, 211, False, "Eritrea", 1) # Eritrea is currently unranked
}

def eligible(country, group, group_num_federations):
    country_federation = country.federation.value
    group_federations = group_num_federations[group]
    if country_federation in group_federations and country_federation != "UEFA": # Cannot have more than one country from a federation unless it is UEFA
        return False
    elif country_federation == "UEFA" and group_federations.count("UEFA") == 2: # Cannot have more than two UEFA teams 
        return False
    else:
        return True
    
def draw_pot(pot, groups_left, draw, group_num_federations, ignored_teams):
    random.shuffle(pot)
    for i in range(len(pot)):
        random.shuffle(groups_left)
        drawn = False
        for group in groups_left:
            if eligible(pot[i], group, group_num_federations): # Check if the country can be drawn into the group
                draw[group].append(pot[i])
                group_num_federations[group].append(pot[i].federation.value)
                groups_left.remove(group)
                drawn = True
                break
        if not drawn:
            ignored_teams.append(pot[i])
    return draw, group_num_federations, ignored_teams

def extract_teams(pot, desired_federation):
    teams = []
    teams_to_remove = []
    for country in pot:
        if country.federation == desired_federation:
            teams.append(country)
            teams_to_remove.append(country)
    for country in teams_to_remove:
        pot.remove(country)
    return pot, teams
    
def draw_uefa_teams(pot, eligible_groups, draw, group_num_federations, group_names):
    used_groups = []
    for country in pot:
        draw[eligible_groups[0]].append(country)
        group_num_federations[eligible_groups[0]].append(country.federation.value)
        used_groups.append(eligible_groups[0])
        eligible_groups.pop(0)
        if len(eligible_groups) == 0: # reset the eligible groups once every group has a UEFA team
            eligible_groups = group_names.copy()
            for group in used_groups:
                eligible_groups.remove(group)
            random.shuffle(eligible_groups)
    return draw, group_num_federations, used_groups

def get_leftover_groups(used_groups, group_names):
    leftover_groups = group_names.copy()
    for group in used_groups:
        leftover_groups.remove(group)
    return leftover_groups
    

def create_draw(potA, potB, potC, potD):
    # Create the groups
    draw = defaultdict(list)
    group_num_federations = defaultdict(list)
    group_names = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
    # Draw the host country into Group A
    host = potA.pop(0)
    draw['A'].append(host)
    group_num_federations['A'].append(host.federation.value)
    
    # Seperate uefa teams
    potA, uefa_teams_potA = extract_teams(potA, Federation.UEFA)
    potB, uefa_teams_potB = extract_teams(potB, Federation.UEFA)
    potC, uefa_teams_potC = extract_teams(potC, Federation.UEFA)
    potD, uefa_teams_potD = extract_teams(potD, Federation.UEFA)
    
    # Draw the UEFA teams such that every group has one UEFA team, but none have more than two
    eligible_groups = group_names.copy()
    eligible_groups.pop(0) #remove group A as group A already has a pot A team
    random.shuffle(eligible_groups)
    if (len(uefa_teams_potA) != 0):
        for country in uefa_teams_potA:
            draw[eligible_groups[0]].append(country)
            group_num_federations[eligible_groups[0]].append(country.federation.value)
            eligible_groups.pop(0)
    potA_leftover_groups = eligible_groups.copy()  
    
    # Draw pot B UEFA teams  
    eligible_groups.append('A') #re-add group A now that all pot A UEFA teams are drawn
    random.shuffle(eligible_groups) # do not fully reset eligible groups to guarantee each group gets one UEFA team
    used_for_potB = []
    if (len(uefa_teams_potB) != 0):
        draw, group_num_federations, used_for_potB = draw_uefa_teams(uefa_teams_potB, eligible_groups, draw, group_num_federations, group_names)
    # Get groups that do not have a pot B team
    potB_leftover_groups = get_leftover_groups(used_for_potB, group_names)
    
    # Draw pot C UEFA teams
    eligible_groups = group_names.copy()
    for group in eligible_groups.copy(): # remove groups with two UEFA teams already from the eligible groups pool
        if group_num_federations[group].count("UEFA") == 2:
            eligible_groups.remove(group)
    random.shuffle(eligible_groups)
    used_for_potC = []
    if (len(uefa_teams_potC) != 0):
        draw, group_num_federations, used_for_potC = draw_uefa_teams(uefa_teams_potC, eligible_groups, draw, group_num_federations, group_names)
    # Get groups that do not have a pot C team
    potC_leftover_groups = get_leftover_groups(used_for_potC, group_names)
    
    # Draw pot D UEFA teams
    eligible_groups = group_names.copy()
    for group in eligible_groups.copy(): # remove groups with two UEFA teams already from the eligible groups pool
        if group_num_federations[group].count("UEFA") == 2:
            eligible_groups.remove(group)
    random.shuffle(eligible_groups)
    used_for_potD = []
    if (len(uefa_teams_potD) != 0):
        draw, group_num_federations, used_for_potD = draw_uefa_teams(uefa_teams_potD, eligible_groups, draw, group_num_federations, group_names)
    # Get groups that do not have a pot D team
    potD_leftover_groups = get_leftover_groups(used_for_potD, group_names)
    
    # Draw the remaining Pot A teams
    random.shuffle(potA)
    for i in range(len(potA)):
        draw[potA_leftover_groups[i]].append(potA[i])
        group_num_federations[potA_leftover_groups[i]].append(potA[i].federation.value)
    
    ignored_teams = [] # check if any teams got ignored
        
    # Draw the Pot B teams
    draw, group_num_federations, ignored_teams = draw_pot(potB, potB_leftover_groups.copy(), draw, group_num_federations, ignored_teams)
        
    # Draw the Pot C teams
    draw, group_num_federations, ignored_teams = draw_pot(potC, potC_leftover_groups.copy(), draw, group_num_federations, ignored_teams)
    
    # Draw the Pot D teams
    draw, group_num_federations, ignored_teams = draw_pot(potD, potD_leftover_groups.copy(), draw, group_num_federations, ignored_teams) 
    
    # If a country wasn't sorted due to the draw restrictions, find another country to "swap" it with, while still maintaining
    # the draw restrictions
    can_not_sort = False
    while (len(ignored_teams) > 0):
        ignored_team_pot = ignored_teams[0].pot
        ignored_team_federation = ignored_teams[0].federation.value
        group_missing_team = min(draw, key=lambda k: len(draw[k]))
        no_swap = True
        for group, countries in draw.items():
            if group == group_missing_team: # Skip over the group missing a team
                continue
            potential_swap_group = True
            potential_swap_country = []
            for country in countries:
                if country.federation.value == ignored_team_federation:
                    potential_swap_group = False
                    break # missing team cannot be added
                if country.pot == ignored_team_pot: # only one team from each pot in a group
                    potential_swap_country.append(country)
            if potential_swap_group:
                can_swap = True
                # check if the potential swap country does not share a federation with the countries in the group missing one
                if potential_swap_country[0].federation.value == "UEFA":
                    uefa_count = 0
                    for country in draw[group_missing_team]:
                        if country.federation.value == potential_swap_country[0].federation.value:
                            uefa_count = uefa_count + 1
                        if uefa_count == 2:
                            can_swap = False
                            break
                else:
                    for country in draw[group_missing_team]:     
                        if country.federation.value == potential_swap_country[0].federation.value:
                            can_swap = False
                            break
                if can_swap:
                    no_swap = False
                    draw[group_missing_team].append(potential_swap_country[0])
                    draw[group].remove(potential_swap_country[0])
                    draw[group].append(ignored_teams[0])
                    ignored_teams.pop(0)
                    break
            if len(potential_swap_country) > 0: # remove a country that could have been accidentally set
                potential_swap_country.pop(0)
        if no_swap:
            can_not_sort = True
            break
                
    # Display results
    if can_not_sort: # If the left out team cannot be swapped into another group due to the draw restrictions
        print("\n" + ignored_teams[0].name + " could not be sorted into a group. Please try again.")
    else:
        print("\nThe countries have been drawn as follows:")
        draw = dict(sorted(draw.items()))
        for group, countries in draw.items():
            print("Group " + group)
            for country in countries:
                print(country.name)
            print("")
            
def select_teams():
    print("When inputting countries, enter the name of the country exactly as it appears on the FIFA world rankings list.")
    host = input("Select the host nation: \n").lower()

    host_country = countries.get(host)
    if not host_country:
        raise ValueError(f"Invalid Country")
    
    host_country.make_host()
    countries_chosen = [host_country]      
    
    # Input UEFA teams
    uefas = input("Choose 13 UEFA teams to enter the draw. Please format your choices like this: <Example Country 1>, <Example Country 2>, ...\n").lower()
    
    uefas_list = uefas.split(", ")
    if len(uefas_list) != 13: # Make sure exactly 13 teams were inputted
        raise ValueError(f"Make sure to input exactly 13 teams.")
    
    for country in uefas_list:
        uefa_country = countries.get(country)
        if not uefa_country:
            raise ValueError(f"Invalid Country")
        if uefa_country.federation.value != "UEFA": # Check if the inputted country is from UEFA
            raise ValueError(f"{uefa_country.name} is not part of UEFA!")
        if uefa_country in countries_chosen:
            raise ValueError(f"Duplicate Country Chosen")
        countries_chosen.append(uefa_country)
        
    # Input CAF teams
    cafs = input("Choose 5 CAF teams to enter the draw.\n").lower()
    
    cafs_list = cafs.split(", ")
    if len(cafs_list) != 5: # Make sure exactly 5 teams were inputted
        raise ValueError(f"Make sure to input exactly 5 teams.")
    
    for country in cafs_list:
        caf_country = countries.get(country)
        if not caf_country:
            raise ValueError(f"Invalid Country")
        if caf_country.federation.value != "CAF": # Check if the inputted country is from CAF
            raise ValueError(f"{caf_country.name} is not part of CAF!")
        if caf_country in countries_chosen:
            raise ValueError(f"Duplicate Country Chosen")
        countries_chosen.append(caf_country)
    
    # Input CONMEBOL teams
    conmebols = input("Choose 4 CONMEBOL teams to enter the draw.\n").lower()
    
    conmebols_list = conmebols.split(", ")
    if len(conmebols_list) != 4: # Make sure exactly 4 teams were inputted
        raise ValueError(f"Make sure to input exactly 4 teams.")
    
    for country in conmebols_list:
        conmebol_country = countries.get(country)
        if not conmebol_country:
            raise ValueError(f"Invalid Country")
        if conmebol_country.federation.value != "CONMEBOL": # Check if the inputted country is from CONMEBOL
            raise ValueError(f"{conmebol_country.name} is not part of CONMEBOL!")
        if conmebol_country in countries_chosen:
            raise ValueError(f"Duplicate Country Chosen")
        countries_chosen.append(conmebol_country)
        
    # Input AFC teams
    afcs = input("Choose 4 AFC teams to enter the draw.\n").lower()
    
    afcs_list = afcs.split(", ")
    if len(afcs_list) != 4: # Make sure exactly 4 teams were inputted
        raise ValueError(f"Make sure to input exactly 4 teams.")
    
    for country in afcs_list:
        afc_country = countries.get(country)
        if not afc_country:
            raise ValueError(f"Invalid Country")
        if afc_country.federation.value != "AFC": # Check if the inputted country is from AFC
            raise ValueError(f"{afc_country.name} is not part of AFC!")
        if afc_country in countries_chosen:
            raise ValueError(f"Duplicate Country Chosen")
        countries_chosen.append(afc_country)
    
    # Input CONCACAF teams
    concacafs = input("Choose 3 CONCACAF teams to enter the draw.\n").lower()
    
    concacafs_list = concacafs.split(", ")
    if len(concacafs_list) != 3: # Make sure exactly 3 teams were inputted
        raise ValueError(f"Make sure to input exactly 3 teams.")
    
    for country in concacafs_list:
        concacaf_country = countries.get(country)
        if not concacaf_country:
            raise ValueError(f"Invalid Country")
        if concacaf_country.federation.value != "CONCACAF": # Check if the inputted country is from CONCACAF
            raise ValueError(f"{concacaf_country.name} is not part of CONCACAF!")
        if concacaf_country in countries_chosen:
            raise ValueError(f"Duplicate Country Chosen")
        countries_chosen.append(concacaf_country)
        
    # Input the winner of the AFC vs CONMEBOL playoff.
    first_playoff_winner = input("Choose 1 team from either AFC or CONMEBOL to enter the draw that has not already been selected.\n").lower()
    first_playoff_country = countries.get(first_playoff_winner)
    if not first_playoff_country:
        raise ValueError(f"Invalid Country")
    if first_playoff_country in countries_chosen:
        raise ValueError(f"Duplicate Country Chosen")
    countries_chosen.append(first_playoff_country)
    
    # Input the winner of the OFC vs CONCACAF playoff.
    second_playoff_winner = input("Choose 1 team from either OFC or CONCACAF to enter the draw that has not already been selected.\n").lower()
    second_playoff_country = countries.get(second_playoff_winner)
    if not second_playoff_country:
        raise ValueError(f"Invalid Country")
    if second_playoff_country in countries_chosen:
        raise ValueError(f"Duplicate Country Chosen")
    countries_chosen.append(second_playoff_country)
        
    return countries_chosen

def create_pots(countries):
    # The host nation always goes into potA
    potA = []
    potA.append(countries.pop(0))
    
    # pots are decided by world rankings
    countries.sort(key = lambda country: country.ranking)
    potA = potA + countries[:7]
    potB = countries[7:15]
    potC = countries[15:23]
    potD = countries[23:]
    
    for country in potB:
        country.set_pot(2)
    for country in potC:
        country.set_pot(3)
    for country in potD:
        country.set_pot(4)
    
    return potA, potB, potC, potD
        
selected_countries = select_teams()
potA, potB, potC, potD = create_pots(selected_countries)

create_draw(potA, potB, potC, potD)
