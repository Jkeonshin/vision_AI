

times = ["09:00", "10:00", "11:00", "12:00", "13:00"]  
scores = [25, 35, 78, 45, 82]                          

total = 0                  
max_score = scores[0]      
max_time = times[0]        

for time, score in zip(times, scores): 
    total += score          
    if score > max_score:   
        max_score = score   
        max_time = time     

print(f"합계 {total}, 평균 {total / len(scores):.1f}")
print(f"최고 {max_score}점 ({max_time})")             

for time, score in zip(times, scores):
    if score >= 70:                     
        print(f"{time} {score}점")      