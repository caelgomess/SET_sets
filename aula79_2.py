s1 = set()
s1.add('Cael') # .add só aceita um valor.
s1.update(('Bia',))  # aparecerá Bia
#s1.update('Bia') # Aparecerá {'b'}, 'i', 'a',}
# s1.clear() # limpa o set

s1.discard('Bia')  # removerá o valor passado para dentro do discard
print(s1)  # aparecerá apenas o 'Cael' porque eu removi 'Bia'

# ____________________________________


s2 = {1, 2, 3}
s3 = {2, 3, 4}

s4 = s2 | s3  # une os set e nao mostra valores repetidos  = {1, 2, 3, 4}
s4 = s2 & s3  # pega o valor que tem no set 1 e se esse mesmo valor tiver em set 2 = {2, 3}
s4 = s2 - s3  # pega o valor que está sozinho a esquerda do primeiro set
s4 = s2 ^ s3  # pega os itens que não estao em ambos

