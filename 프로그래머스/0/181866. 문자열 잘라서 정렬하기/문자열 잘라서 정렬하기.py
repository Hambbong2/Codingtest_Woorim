def solution(myString):
    answer = []
    temp = ""
    
    for idx, s in enumerate(myString):
        if s == "x":
            
            if temp != "": # 엣지케이스 생각하기 xx가 여러개일때. 원래 구조에는 x가 나올때마다 초기화하듯 기존 temp 저장하고 temp를 초기화했다. 그런데 xx가 2개이상이면 x가 나올때마다 초기화 된 "" 빈문자열을 저장하게 된다. 
                answer.append(temp)
                temp = ""
            continue
            
        if idx == len(myString)-1:
            temp += s
            answer.append(temp)
        
        temp += s
    
 
    return sorted(answer)