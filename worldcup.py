# ****************************************************** WORK IN PROGRESS **************************************************************
#
# Currently able to sort the 32 countries who qualified for the 2022 World Cup into groups based on FIFA's real life constraints used
# for World Cup Draws. Countries are at first sorted into four pots; the pots used for the 2022 World Cup are used here. On rare
# occasions a team is unable to be sorted; should this happen it is printed to the terminal.
#
# FIFA's draw constraints are as follows:
#   1. There must be only one team from each pot per group.
#   2. The host nation (in 2022, Qatar) is always drawn out of pot 1 into Group A
#   3. There must be at least one team from UEFA per group, but no more than two
#   4. All other federations are not allowed more than one team per group. 
#
# Future features of this project will include
#   1. The user will be able to choose whether to sort 16, 32, or 48 teams into a group
#   2. The user will be able to choose which countries they want to sort, adhering to FIFA's restrictions on how many countries per
#      Federation can qualify for the World Cup
#       a. For example, only 13 UEFA teams were allowed to qualify for the 2022 World Cup, so if the user chooses 32 teams, they must
#          pick 13 UEFA teams. 
#   3. The user will be able to choose whether or not to use the FIFA World Rankings for the Men's teams or the Women's teams. 
#   4. The user will be able to designate which country is the host.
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
        
qatar = Country(Federation.AFC, 50, True, "Qatar", 1)
brazil = Country(Federation.CONMEBOL, 1, False, "Brazil", 1)
belgium = Country(Federation.UEFA, 2, False, "Belgium", 1)
france = Country(Federation.UEFA, 3, False, "France", 1)
argentina = Country(Federation.CONMEBOL, 4, False, "Argentina", 1)
england = Country(Federation.UEFA, 5, False, "England", 1)
spain = Country(Federation.UEFA, 7, False, "Spain", 1)
portugal = Country(Federation.UEFA, 8, False, "Portugal", 1)
mexico = Country(Federation.CONCACAF, 9, False, "Mexico", 2)
netherlands = Country(Federation.UEFA, 10, False, "Netherlands", 2)
denmark = Country(Federation.UEFA, 11, False, "Denmark", 2)
germany = Country(Federation.UEFA, 12, False, "Germany", 2)
uruguay = Country(Federation.CONMEBOL, 13, False, "Uruguay", 2)
switzerland = Country(Federation.UEFA, 14, False, "Switzerland", 2)
united_states = Country(Federation.CONCACAF, 15, False, "United States", 2)
croatia = Country(Federation.UEFA, 16, False, "Croatia", 2)
senegal = Country(Federation.CAF, 20, False, "Senegal", 3)
iran = Country(Federation.AFC, 21, False, "Iran", 3)
japan = Country(Federation.AFC, 23, False, "Japan", 3)
morocco = Country(Federation.CAF, 24, False, "Morocco", 3)
serbia = Country(Federation.UEFA, 25, False, "Serbia", 3)
poland = Country(Federation.UEFA, 26, False, "Poland", 3)
south_korea = Country(Federation.AFC, 29, False, "South Korea", 3)
tunisia = Country(Federation.CAF, 35, False, "Tunisia", 3)
cameroon = Country(Federation.CAF, 37, False, "Cameroon", 4)
canada = Country(Federation.CONCACAF, 38, False, "Canada", 4)
ecuador = Country(Federation.CONMEBOL, 46, False, "Ecuador", 4)
saudi_arabia = Country(Federation.AFC, 49, False, "Saudi Arabia", 4)
ghana = Country(Federation.CAF, 61, False, "Ghana", 4)
wales = Country(Federation.UEFA, 18, False, "Wales", 4)
costa_rica = Country(Federation.CONCACAF, 31, False, "Costa Rica", 4)
australia = Country(Federation.AFC, 42, False, "Australia", 4)
    
potA = [qatar, brazil, belgium, france, argentina, england, spain, portugal]
potB = [mexico, netherlands, denmark, germany, uruguay, switzerland, united_states, croatia]
potC = [senegal, iran, japan, morocco, serbia, poland, south_korea, tunisia]
potD = [cameroon, canada, ecuador, saudi_arabia, ghana, wales, costa_rica, australia]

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
        print(ignored_teams[0].name + " could not be sorted into a group. Please try again.")
    else:
        draw = dict(sorted(draw.items()))
        for group, countries in draw.items():
            print("Group " + group)
            for country in countries:
                print(country.name)
            print("")           

create_draw(potA, potB, potC, potD)
