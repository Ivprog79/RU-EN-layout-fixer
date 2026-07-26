#Изменение русских символов на английские
def rus_to_eng(rus_string_input):
    eng_string_output = []
    for i in range(len(rus_string_input)):
        if rus_string_input[i] == " ": eng_string_output.append(" "); continue
        elif rus_string_input[i] not in rus_dict: eng_string_output.append(rus_string_input[i]); continue
        eng_string_output.append(rus_dict[rus_string_input[i]])
    return "".join(eng_string_output)

#Изменение английских символов на русские
def eng_to_rus(eng_string_input):
    rus_string_output = []
    for i in range(len(eng_string_input)):
        if eng_string_input[i] == " ": rus_string_output.append(" "); continue
        elif eng_string_input[i] not in eng_dict: rus_string_output.append(eng_string_input[i]); continue
        rus_string_output.append(eng_dict[eng_string_input[i]])
    return "".join(rus_string_output)

#Словари для замены символов
eng_dict = {
    # Заглавные
    'Q': 'Й', 'W': 'Ц', 'E': 'У', 'R': 'К', 'T': 'Е', 'Y': 'Н', 'U': 'Г', 'I': 'Ш', 'O': 'Щ', 'P': 'З', '[': 'Х', ']': 'Ъ',
    'A': 'Ф', 'S': 'Ы', 'D': 'В', 'F': 'А', 'G': 'П', 'H': 'Р', 'J': 'О', 'K': 'Л', 'L': 'Д', ';': 'Ж', "'": 'Э',
    'Z': 'Я', 'X': 'Ч', 'C': 'С', 'V': 'М', 'B': 'И', 'N': 'Т', 'M': 'Ь', ',': 'Б', '.': 'Ю', '/': '.', 'Ё': '~',
    
    # Строчные
    'q': 'й', 'w': 'ц', 'e': 'у', 'r': 'к', 't': 'е', 'y': 'н', 'u': 'г', 'i': 'ш', 'o': 'щ', 'p': 'з', '[': 'х', ']': 'ъ',
    'a': 'ф', 's': 'ы', 'd': 'в', 'f': 'а', 'g': 'п', 'h': 'р', 'j': 'о', 'k': 'л', 'l': 'д', ';': 'ж', "'": 'э',
    'z': 'я', 'x': 'ч', 'c': 'с', 'v': 'м', 'b': 'и', 'n': 'т', 'm': 'ь', ',': 'б', '.': 'ю', 'ё': '`'
}
rus_dict = {
    # Заглавные
    'Й': 'Q', 'Ц': 'W', 'У': 'E', 'К': 'R', 'Е': 'T', 'Н': 'Y', 'Г': 'U', 'Ш': 'I', 'Щ': 'O', 'З': 'P', 'Х': '[', 'Ъ': ']',
    'Ф': 'A', 'Ы': 'S', 'В': 'D', 'А': 'F', 'П': 'G', 'Р': 'H', 'О': 'J', 'Л': 'K', 'Д': 'L', 'Ж': ';', 'Э': "'",
    'Я': 'Z', 'Ч': 'X', 'С': 'C', 'М': 'V', 'И': 'B', 'Т': 'N', 'Ь': 'M', 'Б': ',', 'Ю': '.', '.': '/', '~': 'Ё',
    
    # Строчные
    'й': 'q', 'ц': 'w', 'у': 'e', 'к': 'r', 'е': 't', 'н': 'y', 'г': 'u', 'ш': 'i', 'щ': 'o', 'з': 'p', 'х': '[', 'ъ': ']',
    'ф': 'a', 'ы': 's', 'в': 'd', 'а': 'f', 'п': 'g', 'р': 'h', 'о': 'j', 'л': 'k', 'д': 'l', 'ж': ';', 'э': "'",
    'я': 'z', 'ч': 'x', 'с': 'c', 'м': 'v', 'и': 'b', 'т': 'n', 'ь': 'm', 'б': ',', 'ю': '.', '`': 'ё'
}

#Ввод/Получение строки
input_string = input()

#Анализ языка для замены
to_rus = 1
if input_string[0] not in eng_dict:
    for i in range(len(input_string)):
        if input_string[i] in rus_dict: to_rus = 0; print(rus_to_eng(input_string)); break
else: print(eng_to_rus(input_string))