class Solution:
    def isPalindrome(self, s: str) -> bool:
        p1=0
        p2=len(s)-1
        while p1<p2:
            if not s[p1].isalnum():
                p1+=1
                continue
            if not s[p2].isalnum():
                p2-=1
                continue
            if not s[p1].upper()==s[p2].upper():
                return False
            p1+=1
            p2-=1
        return True


def main():
    s1=Solution()
    print(s1.isPalindrome("Was it a car or a cat I saw?"))

if __name__ == "__main__":
    main()