class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        basket = {}

        start = 0
        end = 0

        n = len(fruits)

        max_fruits = 0

        while end < n:
            # Take the end
            fruit = fruits[end]
            fruits_in_basket = basket.get(fruit, 0)
            basket[fruit] = fruits_in_basket + 1

            # Check the condition
            while len(basket) > 2:
                left_fruit = fruits[start]
                left_fruit_in_basket = basket.get(left_fruit, 0)
                left_fruit_in_basket -= 1
                start += 1
                if left_fruit_in_basket == 0:
                    basket.pop(left_fruit)
                else:
                    basket[left_fruit] = left_fruit_in_basket
            
            max_fruits = max(end - start + 1, max_fruits)

            end += 1

        return max_fruits

if __name__ == '__main__':
    print(Solution().totalFruit([1,2,3,2,2]))