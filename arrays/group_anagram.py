# Given an array of strings strs, group all anagrams together into sublists. 
# You may return the output in any order.

class  Anagram():
     def __init__(self):
          pass
     def is_anagram(self,str1:str,str2:str):
         print(str1,str2,'in is anagram')
         count1={}
     
     
         if(len(str1)!=len(str2)):
             return False
         print(len(str1))
         for i,val in enumerate(str1):
             print(1,val)
             count1[val]=count1.get(val,0)+1
             
     
     
         count2={}
         for i,val in enumerate(str2):
              count2[val]=count2.get(val,0)+1
                 
     
         for i,val in enumerate(str1):
              if count1.get(val)!=count2.get(val):
                   return False
         return True
     def group_anagrams(self,strs:list[str]):

          result=[]

          temp=[]
          added=set()
          for index,item in enumerate(strs):

               if item in added:
                    continue
            
               temp.append(item)
               added.add(item)
               for i in range(index+1,len(strs)):

                    
                  
                    if self.is_anagram(item,strs[i]):
                         
                         temp.append(strs[i])
                         added.add(strs[i])
                        

               result.append(temp)
               temp=[]
          return result


anagram=Anagram()

print(anagram.group_anagrams(["act","pots","tops","cat","stop","hat"]))



class AnagramOptimal():
     def __init__(self):
          pass
     def group_anagrams(self,strs:list[str]):
          result={}
          for item in strs:
               count=[0]*26
               for char in item:
                    count[ord(char)-ord('a')]+=1
               key=tuple(count)
               if key not in result:
                    result[key]=[]
               result[key].append(item)
               
               

                
          return list(result.values())