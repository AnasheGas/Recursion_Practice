def findTargetStrInWord(word, targetStr,count=0):
    
    if(word == ""):
        return False
    elif(len(word) < len(targetStr)):
        return False
    
    if(word[1:len(targetStr)] == targetStr):
        return 
    else:
        return findTargetStrInWord(word[1:], targetStr)

def main():
    myWord = "abcdef"
    myTarget = "cd"
    print(findTargetStrInWord(myWord, myTarget))

if __name__ == "__main__":
    main()
