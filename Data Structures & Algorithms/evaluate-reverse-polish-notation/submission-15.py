class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st=[]
        sum=0
        for i in tokens:
            try:
                st.append(int(i))
            except ValueError:
                
            
                if i=='*':
                    b=st[-1]
                    st.pop()
                    a=st[-1]
                    st.pop()
                    st.append(a*b)
                    
                
                elif i=='+':
                    b=st[-1]
                    st.pop()
                    a=st[-1]
                    st.pop()
                    st.append(a+b)

                elif i=='-':
                    b=st[-1]
                    st.pop()
                    a=st[-1]
                    st.pop()
                    st.append(a-b)

                elif i=='/':
                    b=st[-1]
                    st.pop()
                    a=st[-1]
                    st.pop()
                    st.append(int(a/b))
        return st[-1]


            
                