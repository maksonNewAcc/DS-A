class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack=[]
        for token in tokens:
            if len(token)>1 or token.isdigit():
                stack.append(int(token))
            else:
                match token:
                    case "+":
                        stack.append(stack.pop()+stack.pop())
                    case "-":
                        stack.append(-stack.pop()+stack.pop())
                    case "*":
                        stack.append(stack.pop()*stack.pop())
                    case "/":
                        a=stack.pop()
                        b=stack.pop()
                        stack.append(int(b/a))

        return stack.pop()

def main():
    sol=Solution()
    tokens=["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
    print(sol.evalRPN(tokens))

if __name__ == "__main__":
    main()