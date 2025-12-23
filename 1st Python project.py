#Number Analyzer

#Function to get input
def get_nums():
    nums = []
    n=int(input("How many numbers do you want to analyze? "))
    for i in range (n):
        numbers=int(input("Enter number:"))
        nums.append(numbers)
    return nums

#Function to analyze the numbers.
def analyze_numbers(nums):
    even_count=0
    odd_count=0
    for numbers in nums:
        if numbers % 2 == 0:
            even_count+=1
        else:
            odd_count+=1
    minimum=min(nums)
    maximum=max(nums)
    average=sum(nums)/len(nums)
    return even_count,odd_count,minimum,maximum,average

nums=get_nums()
even_count,odd_count,minimum,maximum,average=analyze_numbers(nums)

print("Even_count= ",even_count,"\nOdd count= ",odd_count, "\nMinimum= ",minimum,"\nMaximum",maximum,"\nAverage",average)