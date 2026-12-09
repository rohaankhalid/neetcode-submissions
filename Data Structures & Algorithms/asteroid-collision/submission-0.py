class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []

        for ast in asteroids:
            destroyed = False

            while stack and stack[-1] > 0 and ast < 0:
                prevAst = stack[-1]

                if prevAst < abs(ast):
                    stack.pop()

                elif prevAst == abs(ast):
                    stack.pop()
                    destroyed = True
                    break
                    
                else:
                    destroyed = True
                    break

            if not destroyed:
                stack.append(ast)

        return stack



        

                
