def find_nth(string, substring, n):
   if (n == 0):
       return string.find(substring)
   else:
       return string.find(substring, find_nth(string, substring, n - 1) + 1)

def extract_between(s, str1, str2, N=0):
    start_index = find_nth(s, str1, N)
    if start_index == -1:
        return None
    start_index += len(str1)
    end_index = s.find(str2, start_index)
    if end_index == -1:
        return None
    return s[start_index:end_index]