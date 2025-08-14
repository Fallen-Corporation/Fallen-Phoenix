import pathlib
import os

base_path = pathlib.Path(__file__).parent.resolve()
initialOptionSelected = ''
secondOptionSelected = ''
tag_input = 'taggerihardlyknowher'
tag_input2 = "yeeet"
statehistorypath = "history/states"
stateids = []
statefiles = []
files = [f for f in pathlib.Path().iterdir() if f.is_file()]

selectorOptionLay1 = ["selectStatesManual", "selectAllCores", "selectAllOwned", "selectAllClaims"]
selectorOptionLay2 = ["addCoreOf", "removeCoreOf", "addClaimBy", "removeClaimBy", "setOwner"]
while not initialOptionSelected in selectorOptionLay1:
    initialOptionSelected = input("Select an option: selectStatesManual to manually select states, selectAllCores to select all cores of a tag, selectAllOwned to select all owned states of a tag, selectAllClaims to select all claims of a tag: ")

tempfile = 0
statefile = None

if initialOptionSelected == "selectStatesManual":
    stateids = [i for i in input("Enter all state ids you wish to edit. Include only numbers separated by a space: ").split()]
    statefiles = []
    for file in files:
        tempfile = str(file).replace(" ", "").split('-')[0]
        if tempfile in stateids:
            statefiles.append(str(file))
            print(statefiles[-1])               
elif initialOptionSelected == "selectAllCores":
    while not len(tag_input)==3 or not tag_input[0:1].isalpha():
        tag_input = str(input("Enter a tag: ")).upper()
    for file in files:
        tempfile = str(file)
        state_file = open(tempfile, "r")
        for line in state_file.readlines():
            if line.replace(" ", "").replace('\t',"").replace("\n","") == "add_core_of="+tag_input:
                statefiles.append(tempfile)
                print(tempfile)
elif initialOptionSelected == "selectAllOwned":
    while not len(tag_input)==3 or not tag_input[0:1].isalpha():
        tag_input = str(input("Enter a tag: ")).upper()
    for file in files:
        tempfile = str(file)
        state_file = open(tempfile, "r")
        for line in state_file.readlines():
            if line.replace(" ", "").replace('\t',"").replace("\n","") == "owner="+tag_input:
                statefiles.append(tempfile)
                print(tempfile)
elif initialOptionSelected == "selectAllClaims":
    while not len(tag_input)==3 or not tag_input[0:1].isalpha():
        tag_input = str(input("Enter a tag: ")).upper()
    for file in files:
        tempfile = str(file)
        state_file = open(tempfile, "r")
        for line in state_file.readlines():
            if line.replace(" ", "").replace('\t',"").replace("\n","") == "add_claim_by="+tag_input:
                statefiles.append(tempfile)
                print(tempfile)
                
while not secondOptionSelected in selectorOptionLay2:
    secondOptionSelected = input("Select an option:\naddCoreOf to add a core of a tag in each selected state,\nremoveCoreOf to remove all cores of a tag in selected states which have one,\naddCoreBy to add a claim of a tag in each selected state,\nremoveClaimBy to remove all claims of a tag in selected states which have one,\nsetOwner to set the owner of each selected state to a tag.")
readfile = None
rlines = []
writefile = None
wflines = []
templine = ''
if secondOptionSelected == "addCoreOf":
    while not len(tag_input2)==3 or not tag_input2[0:1].isalpha():
        tag_input2 = str(input("Enter a tag: ")).upper()
    for selectedfile in statefiles:
        readfile = open(selectedfile, "r")
        rlines = readfile.readlines()
        writefile = open(selectedfile, "w")
        for line in range(len(rlines)):
            e = rlines[line]
            templine = (rlines[line].replace(" ", "").replace('\t',"").replace("\n",""))
            if (templine+'      ')[:5] == "owner":
                rlines.insert(line, '\t\tadd_core_of = '+tag_input2+'\n')
        rlines = "".join(rlines)
        writefile.write(rlines)
        writefile.close()
if secondOptionSelected == "removeCoreOf":
    while not len(tag_input2)==3 or not tag_input2[0:1].isalpha():
        tag_input2 = str(input("Enter a tag: ")).upper()
    for selectedfile in statefiles:
        print(selectedfile)
        readfile = open(selectedfile, "r")
        rlines = readfile.readlines()
        writefile = open(selectedfile, "w")
        for line in range(len(rlines)):
            e = rlines[line]
            templine = (rlines[line].replace(" ", "").replace('\t',"").replace("\n",""))
            if templine == ("add_core_of="+tag_input2):
                rlines[line] = ''
        rlines = "".join(rlines)
        writefile.write(rlines)
        writefile.close()
if secondOptionSelected == "addClaimBy":
    while not len(tag_input2)==3 or not tag_input2[0:1].isalpha():
        tag_input2 = str(input("Enter a tag: ")).upper()
    for selectedfile in statefiles:
        readfile = open(selectedfile, "r")
        rlines = readfile.readlines()
        writefile = open(selectedfile, "w")
        for line in range(len(rlines)):
            e = rlines[line]
            templine = (rlines[line].replace(" ", "").replace('\t',"").replace("\n",""))
            if (templine+'      ')[:5] == "owner":
                rlines.insert(line, '\t\tadd_claim_by = '+tag_input2+'\n')
        rlines = "".join(rlines)
        writefile.write(rlines)
        writefile.close()
if secondOptionSelected == "removeClaimBy":
    while not len(tag_input2)==3 or not tag_input2[0:1].isalpha():
        tag_input2 = str(input("Enter a tag: ")).upper()
    for selectedfile in statefiles:
        print(selectedfile)
        readfile = open(selectedfile, "r")
        rlines = readfile.readlines()
        writefile = open(selectedfile, "w")
        for line in range(len(rlines)):
            e = rlines[line]
            templine = (rlines[line].replace(" ", "").replace('\t',"").replace("\n",""))
            if templine == ("add_claim_by="+tag_input2):
                rlines[line] = ''
        rlines = "".join(rlines)
        writefile.write(rlines)
        writefile.close()
if secondOptionSelected == "setOwner":
    while not len(tag_input2)==3 or not tag_input2[0:1].isalpha():
        tag_input2 = str(input("Enter a tag: ")).upper()
    for selectedfile in statefiles:
        readfile = open(selectedfile, "r")
        rlines = readfile.readlines()
        writefile = open(selectedfile, "w")
        for line in range(len(rlines)):
            e = rlines[line]
            templine = (rlines[line].replace(" ", "").replace('\t',"").replace("\n",""))
            if (templine+'      ')[:5] == "owner":
                rlines[line] = 'owner = '+tag_input2+'\n'
        rlines = "".join(rlines)
        writefile.write(rlines)
        writefile.close()


