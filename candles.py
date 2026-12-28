# You are in charge of the cake for a child's birthday. It will have one candle for each year 
# of their total age. They will only be able to blow out the tallest of the candles. Your task is to 
# count how many candles are the tallest.
# Example
# The tallest candles are 4 units high. There are 2 candles with this height, so the function should return 2.

def birthdayCakeCandles(candles):
    # Write your code here
    max = candles[0]
    for i in range(0,len(candles)):
        if candles[i] > max:
            max = candles[i]
    count = 0
    for i in range(0,len(candles)):
        if candles[i] == max:
            count = count + 1
    return count

print(birthdayCakeCandles([4,1,2,4]))