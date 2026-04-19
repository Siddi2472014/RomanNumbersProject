#creating class
class Number:
#declaring method that can compute and return the equivalent value of a number in roman numbers(I let the copilot do the special function for the class)
    def to_roman(self, num):
        #putting the numbers as a variable 'values'
        values= [1000, 900, 500, 400,
            100, 90, 50, 40,
            10, 9, 5, 4,
            1]
        #putting the roman numbers as a variable 'symbols'
        symbols= ["M", "CM", "D", "CD",
            "C", "XC", "L", "XL",
            "X", "IX", "V", "IV",
            "I"]
        roman_num = ''
        i = 0
        #loop for the values to calculate the roman number of inputted number by user
        while num > 0:
            for _ in range(num // values[i]):
                roman_num += symbols[i]
                num -= values[i]
            i += 1
        return roman_num
#creating object
num= Number()
#user input
number = int(input("Enter a number: "))
#calling the methods in the class and then returning the roman number of what the user gave
print(num.to_roman(number))