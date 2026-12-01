def solution(myString):
    answer = []
    temp = ""
    
    for idx, s in enumerate(myString):
        if s == "x":
            
            if temp != "":
                answer.append(temp)
                temp = ""
            continue
            
        if idx == len(myString)-1:
            temp += s
            answer.append(temp)
        
        temp += s
    
 
    return sorted(answer)