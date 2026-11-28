import pathlib
import os
import re
#import sys
#import codecs
import tkinter
from tkinter import filedialog
from PIL import Image

#stuff needed later on
base_path = pathlib.Path(__file__).parent.resolve()
create_folders_ind = ''
character_input = ''
create_flag_ind = ''
tag_input = 'taggerihardlyknowher' #lmao
name_input = ''
ideology_input = ''
create_mult_flag_ind = ''

#ideology set up
ideologies = ['nc','c','rs','ds', 'dl', 'dc', 'da', 'd', 'f', 'ns']
ideologies_full = ['national_communism', 'communism', 'radical_socialist', 'socialism', 'liberal_democracy', 'conservative_democracy', 'authoritarian_democracy', 'despotism', 'fascism', 'national_socialism']
ideologies_sub = ['national_communism_subtype', 'communism_subtype', 'radical_socialist_subtype', 'social_democrat_subtype', 'liberal_subtype', 'social_conservative_subtype', 'authoritarian_democracy_subtype', 'despotism_subtype', 'fascism_subtype', 'national_socialism_subtype']

#option to create folders, keeps going until you actually answer y or n
while not (create_folders_ind =='y' or create_folders_ind == 'n'):
    create_folders_ind = input("Create folders (y/n)? ").lower()

#various paths to folders needed
path_array = [str(base_path / folder) for folder in [
    "common/country_tags",
    "common/countries",
    "common/characters",
    "history/countries",
    "history/units",
    "localisation/english",
    "gfx/flags/medium",
    "gfx/flags/small",
    "history/states",
]]

#creates all the folders if they don't exist
if create_folders_ind == 'y':
    for folder in path_array:
        os.makedirs(folder,exist_ok=True)

# Read existing tags from every country-tag file so the generator cannot
# silently create a duplicate tag in a different include file.
existing_tags = set()
if os.path.isdir(path_array[0]):
    for filename in os.listdir(path_array[0]):
        if not filename.lower().endswith(".txt"):
            continue
        with open(os.path.join(path_array[0], filename), "r", encoding="utf-8-sig") as tag_source:
            for match in re.finditer(r"^\\s*([A-Z0-9]{3})\\s*=", tag_source.read(), re.MULTILINE):
                existing_tags.add(match.group(1))

# Choose an unused three-character tag: first character must be a letter.
while True:
    tag_input = input("Choose a tag: ").strip().upper()
    if not re.fullmatch(r"[A-Z][A-Z0-9]{2}", tag_input):
        print("Tags must contain three letters/numbers and begin with a letter.")
        continue
    if tag_input in existing_tags:
        print("That country tag already exists. Choose another.")
        continue
    break

#choose a country name, keeps going until you actually enter something
while not len(name_input)>0:
    name_input = str(input("Choose a country name: "))
    
#choose an ideology, keeps going until you enter something within the ideologies array
while not ideology_input in ideologies:
    ideology_input = str(input("Which ideology is your country: NatCom (nc), Communist (c), RadSoc (rs), SocDem (ds), LibDem (dl), ConDem (dc), AuthDem (da), Despotist (d), Fascist (f) or NatSoc (ns)?"))
    
#sets the number of the ideology to be used for full and sub conversion
ideology_num = ideologies.index(ideology_input)

#opens 02_countries.txt (or creates if it no exist), then adds the country on a new line
tag_file = open(path_array[0]+'/02_countries.txt', "a")
tag_file.write(tag_input+' = "countries/'+name_input+'.txt"\n')
tag_file.close()

#creates a basic countries file called by 02_countries.txt, eastern europe is arbitrary
country_file = open(path_array[1]+'/'+name_input+'.txt', "w")
country_file.write('graphical_culture = eastern_european_gfx \ngraphical_culture_2d = eastern_european_2d\n\ncolor = { 0 0 0 }')
country_file.close()

#creates a basic characters file with a characters block, may later be amended
character_file = open(path_array[2]+'/'+tag_input+'_characters.txt', "w")
character_file.write('characters={\n}')
character_file.close()

#creates a basic history/countries file with capital = 1, 3 research slots, no research and of the ideology chosen
#the indexing ensures the ideology you chose has 70% and the others 10%
#will be incompatible with more than 4 ideologies
history_file = open(path_array[3]+'/'+tag_input+' - '+name_input+'.txt', "w")
history_file.write(
    'capital = 1\n\noob = "'+tag_input+'_1930"\n\n'
    'set_research_slots = 3\n\n'
    '#set_technology = {\n#}\n\n'
    '#recruit_character = \n\n'
    'set_politics = {\n'
    '\truling_party = '+ideologies_full[ideology_num]+'\n'
    '\tlast_election = "1936.1.1"\n'
    '\telection_frequency = 48\n'
    '\telections_allowed = yes\n'
    '}\n\n'
    'set_popularities = {\n'
)

# Give the selected ruling ideology 70% support. Distribute the remaining
# 30% across all nine other ideologies (4% for three, 3% for six).
popularities = {ideology: 3 for ideology in ideologies_full}
popularities[ideologies_full[ideology_num]] = 70
other_ideologies = [ideology for ideology in ideologies_full if ideology != ideologies_full[ideology_num]]
for ideology in other_ideologies[:3]:
    popularities[ideology] += 1

for ideology, popularity in popularities.items():
    history_file.write('\t'+ideology+' = '+str(popularity)+'\n')
history_file.write('}')
history_file.close()

#creates an essentially empty oob
oob_file = open(path_array[4]+'/'+tag_input+'_1930.txt', "w")
oob_file.write('division_template={\n}\nunits = {\n}')
oob_file.close()

#creates a localisation file and adds country name, DEF and AJG
loc_file = open(path_array[5]+'/'+tag_input+'_l_english.yml', "w", encoding='utf-8-sig')
loc_file.write('l_english:\n '+tag_input+': "'+name_input+'"\n '+tag_input+'_DEF: "'+name_input+'"\n '+tag_input+'_ADJ: "'+name_input+'"')
loc_file.close()

#choose a character name, keeps going until you enter one
#character orig is proper case, character input is with _'s and character input tag is full name lowercased with tag at front
while len(character_input) == 0:
    character_input_orig = input("Create a leader?\nEnter 'n' for No, or enter their name: ")
    character_input = character_input_orig.replace(' ', '_')
    character_input_tag = tag_input+'_'+(character_input.lower())

#if not n (you can't have a leader with n as the name) 
#replaces the close bracket in characters file with the basic stuff for a leader, with the right sub ideology
#replaces commented out recruit character with recruiting this one
#adds leader to loc file
if not character_input.lower() == 'n':
    with open(path_array[2]+'/'+tag_input+'_characters.txt', "r") as character_file:
        character_file_data = character_file.read()
        character_file_data = character_file_data.replace('}', '\t'+character_input_tag+' = { \n\t\tname = '+character_input_tag+'\n\t\tportraits = {\n\t\t\tcivilian = {\n\t\t\t\tlarge = GFX_portrait_'+character_input_tag+'\n\t\t\t}\n\t\t}\n\t\tcountry_leader = {\n\t\t\tideology = '+ideologies_sub[ideology_num]+'\n\t\t\texpire = "1960.1.1.1"\n\t\t\tid = -1\n\t\t}\n\t}\n}')
    with open(path_array[2]+'/'+tag_input+'_characters.txt', "w") as character_file:
        character_file.write(character_file_data)
    
    with open(path_array[3]+'/'+tag_input+' - '+name_input+'.txt', "r") as history_file:
        history_file_data = history_file.read()
    history_file_data = history_file_data.replace('#recruit_character =', 'recruit_character = '+character_input_tag)
    with open(path_array[3]+'/'+tag_input+' - '+name_input+'.txt', "w") as history_file:
        history_file.write(history_file_data)

    with open(path_array[5]+'/'+tag_input+'_l_english.yml', "a") as loc_file:
        loc_file.write('\n '+character_input_tag+': "'+character_input_orig+'"\n '+character_input_tag+'_desc: "'+character_input_orig+' Description"')

#choose whether you want a flag, keeps going until you enter y or n
while not (create_flag_ind =='y' or create_flag_ind == 'n'):
    create_flag_ind = input("Use existing .png, .jpg or .tga file to create flags (y/n)? ")

#opens file explorer to pick flag
#resizes flag to large medium and small and puts them in the right place
#tag files are valid (more luck than intentional)
if create_flag_ind == 'y':
    tkinter.Tk().withdraw()
    flag_input = filedialog.askopenfilename(initialdir = "/",title = "Select a Flag",filetypes = (("PNG files","*.png*"),("JPG files","*.jpg*"),("TGA files","*.tga*")))
    flag_orig = Image.open(flag_input)
    flag_name = (os.path.basename(flag_input))[:-4]
    
    flag_large = flag_orig.resize((82, 52))
    flag_large.save(str(base_path)+'/gfx/flags/'+flag_name+'.tga')
    flag_medium = flag_orig.resize((41, 26))
    flag_medium.save(str(base_path)+'/gfx/flags/medium/'+flag_name+'.tga')
    flag_small = flag_orig.resize((10, 7))
    flag_small.save(str(base_path)+'/gfx/flags/small/'+flag_name+'.tga')

    while not (create_mult_flag_ind =='y' or create_mult_flag_ind == 'n'):
        create_mult_flag_ind = input("Create up to three more flags for each other ideology (y/n)? ")
    
    if create_mult_flag_ind == 'y':
        for x in range(1,4):
            try:
                flag_input = filedialog.askopenfilename(initialdir = "/",title = "Select a Flag",filetypes = (("PNG files","*.png*"),("JPG files","*.jpg*"),("TGA files","*.tga*")))
                flag_orig = Image.open(flag_input)
                flag_name = (os.path.basename(flag_input))[:-4]
                
                flag_large = flag_orig.resize((82, 52))
                flag_large.save(str(base_path)+'/gfx/flags/'+flag_name+'.tga')
                flag_medium = flag_orig.resize((41, 26))
                flag_medium.save(str(base_path)+'/gfx/flags/medium/'+flag_name+'.tga')
                flag_small = flag_orig.resize((10, 7))
                flag_small.save(str(base_path)+'/gfx/flags/small/'+flag_name+'.tga')
            except ValueError:
                print("Ended early")



