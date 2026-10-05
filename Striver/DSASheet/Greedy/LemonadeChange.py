class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        change = [0] * 3
        for bill in bills:
            if bill == 5:
                change[0] += 1
            
            elif bill == 10:
                if change[0] < 1:
                    return False
                change[0] -= 1
                change[1] += 1
            else:
                if change[1] >= 1 and change[0] >= 1:
                    change[1] -= 1
                    change[0] -= 1
                
                elif change[0] >= 3:
                    change[0] -= 3
                
                else: return False
        return True
        
if __name__ == '__main__':
    print(Solution().lemonadeChange([5,5,10,20,5,5,5,5,5,5,5,5,5,10,5,5,20,5,20,5]))