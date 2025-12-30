def count_words(txt):
    string_of_text = txt.split()
    return len(string_of_text)

def count_characters(txt):
    nw_txt = txt.lower()
    ch_list = {}
    for ch in nw_txt:
        if ch in ch_list:
            ch_list[ch] += 1
        else:
            ch_list[ch] = 1
    return ch_list

def sort_on(counted):
    return counted["count"]

def sort_dict(ch_dict):
    lista = []
    new_dict={}
    for ch in ch_dict:
        count=ch_dict[ch]
        new_dict = {"char":ch,"count":count}
        lista.append(new_dict)
    lista.sort(reverse=True, key = sort_on)
    return lista

