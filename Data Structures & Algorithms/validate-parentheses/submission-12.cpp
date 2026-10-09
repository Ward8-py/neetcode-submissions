class Solution {
public:
    bool isValid(string s) {
       
        stack<char> st;
        
        int n = s.length()-1;
        if((n+1)%2!=0){return false;}
        if(s[0]==')'||s[0]=='}'||s[0]==']'){return false;}
        if(s[n]=='('||s[n]=='{'||s[n]=='['){return false;}

        for(int i=0; i<s.size();i++){
            if(s[i]=='(' ||s[i]=='{'||s[i]=='['){
                st.push(s[i]);
                //go to the next i directly 
                continue;
            }
            
            if(!st.empty()){
                if(s[i]==')' && st.top()=='('){
                    st.pop();
                }
                else if(s[i]=='}' && st.top()=='{'){
                    st.pop();
                }
                else if(s[i]==']' && st.top()=='['){
                    st.pop();
                }
                else return false;
            }
            
            
        }
        if(st.empty()){
        return true;}
        else return false;
    }
}; 
