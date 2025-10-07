agenda = [('João', '123456789', 'joao@email.com')]
agenda.append(('Maria', '987654321', 'maria@email.com'))
agenda.append(('Mariana', '543216750', 'mariana@email.com'))
i = 0
while i < len(agenda):
 nome, telefone, email = agenda[i]
 print(f'{nome} - {telefone} - {email}')
 i += 1
