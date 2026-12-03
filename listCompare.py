import os

# Was originally designed to compare lists of ip addresses to a master list of IPs and then add them to the master list.
# For now for a text file to be read properly it needs an empty line at the end.
# example with line numbers and " | " acting as a seperator:
# 1 | element
# 2 | element2
# 3 | 

listA = open('smallListA.txt', mode='r') # Old list
listAupdate = open('smallListA.txt', mode='a') 
listB = open('smallListB.txt', mode='r') # New list
listC = open('smallListC.txt', mode='a') # List with only new IPs.

for lineB in listB: # starts with a line from the New list
    green_flag = 0 # initializes and resets the flag.
    
    print("<=== comparing from lineB: " + lineB + "===================>")
    for lineA in listA:
        #print(lineA)
        if lineB == lineA:
            print("[[[" + lineA + " is present in list! ]]]")
            green_flag = 1 # Indicates that the IP is present in the list for later logic.
        else:
            print("XXXXXXX")
    listA.seek(0)
    
    if green_flag != 1: # Adds to the list if the green flag was not raised!
        print(lineB + " added to list!")
        listAupdate.write(lineB) #Might not even need a third list.

    print("<=============================================================>")

#BUG: for some reason the list won't be read in the for loops properly unless
#       there is a empty new line at the end.
