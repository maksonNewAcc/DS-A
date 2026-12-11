class Solution:
    def isValid(self, s: str) -> bool:
            opening={
                "(":")",
                "[":"]",
                "{":"}"
            }
            stack=[]
            if len(s)%2!=0 or s[0] not in opening:
                    return False
            for char in s:
                    if char in opening:
                            stack.append(char)
                    elif stack:
                            if opening[stack.pop()]!=char:
                                    return False
                            
            return not stack
        




def main():
        s="[]"
        sol=Solution()
        print(sol.isValid(s)) 

if __name__ == "__main__":
            main()
