#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp


with open("Day 24/Names/invited_names.txt") as file1:
    list_names = file1.readlines()

with open("Day 24/Letters/starting_letter.txt") as file2:
    invitation_txt = file2.read()

for name in list_names:
    clean_name = name.strip() #delete the \n at the end of the name
    with open(f"Day 24/letter_{clean_name}.txt", mode="w") as file:
        new_txt = invitation_txt.replace("[name]", clean_name) # in python strings are immutable, we have to create a temporary version 'new_text'
        file.write(new_txt)
