class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        st=[]
        answer=[0]*len(temperatures)

        for i,t in enumerate(temperatures):

            if not st:
                st.append((t,i))

            while st and st[-1][0]<t:
                answer[st[-1][1]]=i-st[-1][1]
                st.pop()
            st.append((t,i))

        return answer
