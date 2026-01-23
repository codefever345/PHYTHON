encrypt_map = {
    'A': '!',
    'B': '5',
    'C': '#',
    'D': '$',
    ' ': '@'
}

with open("test/encript",'r') as file:
   
    for line in file:
        for ch in line:
            if ch.upper() in encrypt_map:
                with open("test/en",'a') as file2:
                    file2.write(encrypt_map[ch.upper()])
            else:
                file2.write(ch)



