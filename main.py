
def to_roman(c): 
    roman_numbers = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
        
    }   
    result = 0
   
    
     
    for i in range(0, len(c) - 1):  
        if roman_numbers[c[i]] < roman_numbers[c[i + 1]]: 
            result -= roman_numbers[c[i]] 

        else: 
            result += roman_numbers[c[i]] 

    return result + roman_numbers[c[-1]]
            
            
num = input("Enter a number between 1 and 3999: ")  

print(to_roman(num)) 


