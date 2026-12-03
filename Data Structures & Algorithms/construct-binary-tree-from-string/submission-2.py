class Solution:
    def str2tree(self, s: str) -> Optional[TreeNode]:
        

        root = TreeNode('')
        stack = []

        i = 0
        while i < len(s):

            if s[i] == '(':
                i += 1
            elif s[i] == ')':
                stack.pop()
                i += 1

            else:
                # parse integer here

                start = i

                if s[i] == '-':
                    i += 1
                
                while i < len(s) and s[i].isdigit():
                    i += 1

                node = TreeNode(int(s[start:i]))

                if not stack:
                    root = node

                else:
                    if not stack[-1].left:
                        stack[-1].left = node
                    else:
                        stack[-1].right = node

                stack.append(node)
                

            

        return root
