import sys

#extracting all the codons and their positions
def extract_codon_positions(fragment):   
    counts={}
    for i in range(0,len(fragment)-2,3):
        codon=fragment[i:i+3]
        position = i//3 + 1 #adding the position to the codon
        if codon in counts:
            counts[codon].append(position)
        else:
            counts[codon] = [position]
    return counts

#detecting the start codon and the stop codons
def detect_codon(counts):
    start=[]
    stop=[]
    for codon in counts:
        if codon=="ATG": 
            start.extend(counts[codon])
        if codon in ["TAA","TAG","TGA"]:
            stop.extend(counts[codon])
    return start,stop

#counting the nucleotide
def count_nucleotides(fragment):
    counts={"A":0, "T":0,"C":0,"G":0}
    for letter in fragment:
        counts[letter]+=1
    return counts

#finding a codon(motif search)
def find_codon(fragment,codon_to_find):
    positions=[]
    for i in range(len(fragment)-2):
        if fragment[i:i+3]==codon_to_find:
            positions.append(i)
   
    return positions
    


#Main fonction
def main():
    fragment=input("Enter the fragment of DNA:")
    fragment=fragment.upper()
    for letter in fragment:
        if letter not in "ATCG":
            print("Invalid sequence.")
            sys.exit()
    print("1-find all the codon\n2-detect start and stop codons\n3-count nucleotide\n4-find ATG")
    response=int(input("What do you want to do with this fragment:"))
    if response==1:
        print(extract_codon_positions(fragment))

    elif response==2:
        codons=extract_codon_positions(fragment)
        start,stop=detect_codon(codons)
        print("Start codon found at: ", start)
        print("Stop codon found at: ", stop)

    elif response==3:
        print(count_nucleotides(fragment))

    elif response==4:
        codon_to_find=input("Enter the codon you want to find:")
        positions=find_codon(fragment,codon_to_find)
        if positions:
            print(codon_to_find," found at:", positions)
        else:
            print(codon_to_find," not found.")
    else:
        print("Invalid answer.")


if __name__== "__main__":
    main()