class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #combine cars that pass each other 
        #greedy solution 
        #zip to combine target and position to a car 
        #go backwards from the finish to check when they combine 
        pair = [(p, s) for p, s in zip(position, speed)]
        #sort the cars in order of decending position
        pair.sort(reverse = True)
        stack = []
        for p, s in pair:
            #find how many iterations it takes to reach the target
            #(target - position) // speed
            stack.append((target - p) / s)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)
