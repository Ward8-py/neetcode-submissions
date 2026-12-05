class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        st=[]
        
        slis=[]

        slis=sorted(list(zip(position,speed)))
        

        for i in range(len(slis)-1, -1,-1):

            distance= target - slis[i][0]
            time= distance / slis[i][1]
            st.append(time)

            if i == len(position)-1:
               continue
                
            
           

            elif st[-1]<=st[-2]:
                st.pop()
            
        return len(st)
