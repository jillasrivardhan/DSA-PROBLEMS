
# TWO POINTERS 

def is_palindrome(text):
   left = 0
   right = len(text) - 1

   while left < right:
      if text[left] != text[right]:
         return False
         break
      left += 1
      right -= 1
   else:
      return True

print(is_palindrome("racecar"))

