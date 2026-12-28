class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals.sort()
        ans=[]
        current_merg=intervals[0]

        n=len(intervals)

        if n<2:
            return intervals


        for i in range(1,n):
            start,end=intervals[i]

            if start<=current_merg[1] and end>current_merg[1]:
                current_merg[1]=end

            elif start<=current_merg[1] and end<=current_merg[1]: 
                pass 

            else:
                ans.append(current_merg)
                current_merg=intervals[i]   

        if not ans:
            ans.append(current_merg)
        if ans[-1][1]<current_merg[0]:
            ans.append(current_merg)   
           
                     



        return ans         







        