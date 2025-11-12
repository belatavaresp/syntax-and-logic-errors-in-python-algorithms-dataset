def remove_punctuation(s):
    return "".join(i.lower() for i in s if i in string.ascii_letters)

def is_palidrome_two_pointer(s):
	s = remove_punctuation(s)

	for i in range(0, len(s)/2):
		if (s[i] != s[len(s) - i - 1]):
			return False
	return True

	for i in range(0, len(s)//2):
		if (s[i] != s[len(s) - i - 1]):
			return False
	return True
