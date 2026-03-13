import load_dictionary as ld

loaded_txt = ld.load('../Anagram/2of4brif.txt')
anagram_list = []

user_input = input("What word do you want search for?")

for word in loaded_txt:
    if sorted(user_input) == sorted(word) and word != user_input:
        anagram_list.append(word)