import string


def choose_2(numbers, digits):
    if digits == 1:
        for i in range(len(numbers)):
            yield numbers[i]
    else:
        new_digits = digits - 1
        for i in range(len(numbers)):
            for j in choose_2(numbers, new_digits):
                yield numbers[i] + j


with open("files/p059_cipher.txt") as file:
    encrypted_ascii_temp = file.read()
encrypted_ascii = []
for a in encrypted_ascii_temp.split(","):
    encrypted_ascii.append(int(a))

print(encrypted_ascii)
alphabet = string.ascii_lowercase

# for key in choose_2(alphabet, 3):
#     text = ""
#     flag = True
#     for code_index in range(len(encrypted_ascii)):
#         text += chr(encrypted_ascii[code_index] ^ ord(key[code_index % 3])).lower()
#     if "or" and "this" in text:
#         print(key, text)

key = "exp"
text = ""
s = 0
flag = True
for code_index in range(len(encrypted_ascii)):
    # if chr(encrypted_ascii[code_index] ^ ord(key[code_index % 3])) not in alephba:
    s += encrypted_ascii[code_index] ^ ord(key[code_index % 3])
    text += chr(encrypted_ascii[code_index] ^ ord(key[code_index % 3])).lower()
print(text)
print(s)
