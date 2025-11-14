from tkinter import *
from tkinter import ttk
from functools import partial
import webbrowser

# Cria a Janela Principal
janela = Tk()
janela.title('Sistema Escolar')
janela.geometry('600x400')
janela.configure(bg="#9AB7D3")

#Texto principal e subtítulo do HUD principal (Mostra o primeiro titulo da página inicial do sistema escolar junto com pesquisa do aluno) (os dois invisíveis)
texto_principal = Label(janela, text="Bem vindo!", font=("Caimbra", 18, "bold"), bg="#9AB7D3", fg='black')
texto_principal.place(relx= 0.5, rely= 0.05, anchor="center")

subtitulo = Label(janela, text="Escolha uma Área para Entrar", font=("Caimbra", 16, "bold"), bg="#9AB7D3", fg='black')
subtitulo.place(relx=0.5, rely=0.09, anchor="center")

Titulo = Label(janela, text='Seja bem-vindo ao teste de Sistema Escolar', font=('Caimbra', 18, 'bold'), bg="#9AB7D3", fg='black')
pesquisa_de_aluno = Entry(janela, font=('Caimbra', 20))
cursos = {
    'A.D.S - Análise E Desenvolvimento De Sistemas': ['ADS1', 'ADS2', 'ADS3'], 
    'T.I - Tecnologia Da Informação': ['TI1', 'TI2'], 
    'Ciência Da Computação':['CC1', 'CC2']}  # Lista todos os cursos disponíveis, utilizada mais pra frente
lista_cursos = list(cursos.keys())
materias_cursos = {
    'ADS1': ['AED', 'ESA', 'APS', 'PEC'],
    'ADS2': ['LDP', 'LGPD'],
    'ADS3': ['C#', 'BDD'],
    'TI1': ['LDP', 'RDC', 'SO', 'ADS'],
    'TI2': ['DDS', 'AL', 'GDP', 'LGPD'],
    'CC1': ['AL', 'LDP', 'M I', 'SO'],
    'CC2': ['M II', 'AED', 'TDP', 'CD'],
}
lista_materias = list(materias_cursos.keys())


# Cria a lista flutuante utilizada nos Cursos e Alunos
curso_combobox = materias_cursos.values
combo_box = ttk.Combobox(janela, value=lista_cursos, font=('Caimbra', 17))
combo_box.current(0)

combo_turmas = ttk.Combobox(janela, font=("Caimbra", 17))

# Função que atualiza as turmas com base no curso selecionado
def atualizar_turmas(event):
    curso_selecionado = combo_box.get()
    if curso_selecionado in cursos:
        turmas_disponiveis = cursos[curso_selecionado]
        combo_turmas['values'] = turmas_disponiveis
        combo_turmas.current(0)
    else:
        combo_turmas['values'] = []  # limpa caso não encontre


#Botão para voltar a janela principal de login
def voltar_janela_principal():
    for w in janela.winfo_children():
        w.place_forget()
    texto_principal = Label(janela, text="Bem vindo!", font=("Caimbra", 18, "bold"), bg="#9AB7D3", fg="white")
    texto_principal.place(relx= 0.5, rely= 0.05, anchor="center")

    subtitulo = Label(janela, text="Escolha uma Área para Entrar", font=("Caimbra", 16, "bold"), bg="#9AB7D3", fg="white")
    subtitulo.place(relx=0.5, rely=0.09, anchor="center")

    botao_professor = Button(janela, text="Professor", font=("Caimbra", 18, "bold"), command=lambda: login_professor(), bg="#4682B4", fg="white")
    botao_professor.place(relx=0.3, rely=0.4)

    botao_aluno = Button(janela, text="Aluno", font=("Caimbra", 18, "bold"), command=lambda: login_aluno(), bg="#4682B4", fg="white")
    botao_aluno.place(relx=0.6, rely=0.4)

#Entrar no sistema (pág aluno)
def entrar_sistema(entry_ra, entry_senha_aluno, botao_entrar_login_aluno):

    ra = entry_ra.get().strip().lower()
    senha = entry_senha_aluno.get().strip()
        
    with open('logins_alunos.txt', 'r', encoding='utf-8') as arquivo:
        linhas = [linha.strip() for linha in arquivo.readlines()]
        i: int = 0
        while i < len(linhas):
            if linhas[i].startswith(ra) and linhas[i+1].startswith(senha):
                sistema_escolar()
                i += 1
            else:
                i += 1
        if ra not in linhas or senha not in linhas:
            erro = Label(janela, text='RA ou Senha Incorretos!', font=('Caimbra', 17, 'bold'), fg='red', bg="#9AB7D3")
            erro.place(relx=0.5, rely=0.8, anchor='center')
            erro.after(2000, erro.destroy)


#Página de login dos alunos
def login_aluno():
    for w in janela.winfo_children():
        w.place_forget() 

        botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), fg="yellow", bg="#4682B4")
        botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w") 

        texto_introdutorio_aluno = Label(janela, text="Insira os Dados do Aluno", font=("Caimbra", 18, "bold"), bg="#9AB7D3")
        texto_introdutorio_aluno.place(relx=0.5, rely=0.05, anchor="center")

        texto_ra = Label(janela, text="RA:", font=("Caimbra", 14, "bold"), bg="#9AB7D3")
        texto_ra.place(relx=0.32, rely=0.3, anchor="w")

        entry_ra = Entry(janela, width=45, insertontime=500, insertofftime=500, font=("Caimbra", 12, "bold"))
        entry_ra.place(relx=0.4, rely=0.3, anchor="w")

        texto_senha_aluno = Label(janela, text="Senha:", font=("Caimbra", 14, "bold"), bg="#9AB7D3")
        texto_senha_aluno.place(relx=0.3, rely=0.5, anchor="w")

        entry_senha_aluno = Entry(janela, width=45, insertontime=500, insertofftime=500, font=("Caimbra", 12, "bold"))
        entry_senha_aluno.place(relx=0.4, rely=0.5, anchor="w")

        botao_entrar_login_aluno = Button(janela, text="Entrar", font=("Caimbra", 16, "bold"), command=lambda: entrar_sistema(entry_ra, entry_senha_aluno, botao_entrar_login_aluno), bg="yellow")
        botao_entrar_login_aluno.place(relx=0.5, rely=0.7, anchor="center")


def entrar_sistema_prof(entry_codigo, entry_senha_professor):
    codigo_prof = entry_codigo.get().strip().lower()
    senha_prof = entry_senha_professor.get().strip().lower()

    with open('logins_prof.txt', 'r', encoding='utf-8') as arquivo:
        linhas = [linha.strip() for linha in arquivo.readlines()]
        i = 0
        while i < len(linhas):
            if linhas[i].startswith(codigo_prof) and linhas[i+1].startswith(senha_prof):
                sistema_escolar()
                i += 1
            else:
                i += 1
        if codigo_prof not in linhas or senha_prof not in linhas:
            erro = Label(janela, text='Código ou Senha Incorretos!', font=('Caimbra', 17, 'bold'), fg='red', bg="#9AB7D3")
            erro.place(relx=0.5, rely=0.8, anchor='center')
            erro.after(2000, erro.destroy)

#Página de login dos professores
def login_professor():
    for w in janela.winfo_children():
        w.place_forget()

        botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command = lambda: voltar_janela_principal(), fg="yellow", bg="#4682B4")
        botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

        texto_introdutorio_professor = Label(janela, text="Insira os Dados do Professor", font=("Caimbra", 18, "bold"), bg="#9AB7D3")
        texto_introdutorio_professor.place(relx=0.5, rely=0.05, anchor="center")

        texto_codigo = Label(janela, text="Código Identificador:", font=("Caimbra", 14, "bold"), bg="#9AB7D3")
        texto_codigo.place(relx=0.2415, rely=0.3, anchor="w")

        entry_codigo = Entry(janela, width=45, insertontime=500, insertofftime=500, font=("Caimbra", 12, "bold"))
        entry_codigo.place(relx=0.4, rely=0.3, anchor="w")

        texto_senha_professor = Label(janela, text="Senha:", font=("Caimbra", 14, "bold"), bg="#9AB7D3")
        texto_senha_professor.place(relx=0.34, rely=0.5, anchor="w")

        entry_senha_professor = Entry(janela, width=45, insertontime=500, insertofftime=500, font=("Caimbra", 12, "bold"))
        entry_senha_professor.place(relx=0.4, rely=0.5, anchor="w")

        botao_entrar_login_professor = Button(janela, text="Entrar", font=("Caimbra", 16, "bold"), command=lambda:entrar_sistema_prof(entry_codigo, entry_senha_professor), bg="yellow")
        botao_entrar_login_professor.place(relx=0.5, rely=0.7, anchor="center")



# Carrega o txt dos alunos
def carregar_alunos():
    alunos = {}
    with open('dados_alunos.txt', 'r', encoding='utf-8') as arquivo:
        linhas = [linha.strip() for linha in arquivo.readlines()]
        i = 0
        while i < len(linhas):
            if linhas[i].startswith('Nome:'):
                nome = linhas[i].split(':', 1)[1].strip()
                nota_NP1 = linhas[i+1].split(':', 1)[1].strip()
                nota_NP2 = linhas[i+2].split(':', 1)[1].strip()
                nota_PIM = linhas[i+3].split(':', 1)[1].strip()
                alunos[nome.lower()] = {'Nome': nome, 'Nota_NP1': nota_NP1, 'Nota_NP2': nota_NP2, 'Nota_PIM': nota_PIM}
                i += 4
            else:
                i += 1
    return alunos

# Define o txt como variável global
alunos = carregar_alunos()

#Configurações e criações dos botões (chatooooo):
#--------- CRIAÇÃO DO BOTÃO ALUNOS--------------
def salvar_aluno(input_nome, input_ra, combo_box, input_turma):
    nome = input_nome.cget('text').strip().lower()
    ra = input_ra.get().strip().lower()
    curso = combo_box.get().strip().lower()
    turma = input_turma.get().strip().lower()
    
    with open('cadastro.txt', 'r', encoding='utf-8') as arquivo:
        linhas = [linha.rstrip('\n') for linha in arquivo.readlines()]
    aluno_encontrado = False
    for i in range(len(linhas)):
        if linhas[i] == f'Nome Completo: {nome}':
            linhas[i] = f'Nome Completo: {nome}'
            linhas[i+1] = f'R.A: {ra}'
            linhas[i+2] = f'Curso: {curso}'
            linhas[i+3] = f'Turma: {turma}'
            aluno_encontrado = True
            break
    if not aluno_encontrado:
        with open('cadastro.txt', 'a', encoding='utf-8') as arquivo:
            linhas.append(f'Nome Completo: {nome}')
            linhas.append(f'R.A: {ra}')
            linhas.append(f'Curso: {curso}')
            linhas.append(f'Turma: {turma}')

    with open('cadastro.txt', 'w', encoding='utf-8') as arquivo:
        for linha in linhas:
            arquivo.write(linha + '\n')

    confirm = Label(janela, text='Informações Adicionadas!!', font=('Caimbra', 18, 'bold'), fg='green', bg="#9AB7D3")
    confirm.place(relx=0.5, rely=0.5, anchor='center')
    janela.after(2000, confirm.destroy)
    
    input_ra.delete(0, END)
    combo_box.set('')

nome_completo = None
ra_aluno = None
def info_aluno(nome_capitalized, nome):
    global nome_completo, ra_aluno
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: editar_aluno(nome), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    nome_completo = Label(janela, text='Nome Completo: ', font=('Caimbra', 18), bg="#9AB7D3")
    nome_completo.place(relx=0.1, rely=0.25, anchor='center')
    input_nome = Label(janela, text=nome_capitalized.title(), font=('Caimbra', 17), bg="#9AB7D3")
    input_nome.place(relx=0.3, rely=0.25, anchor='center')

    ra_aluno = Label(janela, text='R.A: ', font=('Caimbra', 18), bg="#9AB7D3")
    ra_aluno.place(relx=0.1, rely=0.35, anchor='center')
    input_ra = Entry(janela, font=('Caimbra', 17))
    input_ra.place(relx=0.3, rely=0.35, anchor='center')

    curso_aluno = Label(janela, text='Curso: ', font=('Caimbra', 18), bg="#9AB7D3")
    curso_aluno.place(relx=0.1, rely=0.45, anchor='center')
    combo_box.place(relx=0.3, rely=0.45, anchor='center')
    combo_box.bind("<<ComboboxSelected>>", atualizar_turmas)

    turma_aluno = Label(janela, text="Turma: ", font=("Caimbra", 18), bg="#9AB7D3")
    turma_aluno.place(relx=0.1, rely=0.55, anchor='center')
    combo_turmas.place(relx=0.3, rely=0.55, anchor='center')

    botao_salvar = Button(janela, text='Salvar', font=('Caimbra', 17, 'bold italic'), command=lambda: salvar_aluno(input_nome, input_ra, combo_box, combo_turmas), bg="#2EB82E", fg="white")
    botao_salvar.place(relx=0.5, rely=0.85, anchor='center')

def editar_aluno(nome):
    global nome_completo
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: mostrar_pesquisa(), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    nome_capitalized = nome.upper()
    Titulo_aluno = Label(janela, text=nome_capitalized, font=('Caimbra', 20, 'bold'), bg="#9AB7D3")
    Titulo_aluno.place(relx=0.5, rely=0.05, anchor='center')

    with open('cadastro.txt', 'r', encoding='utf-8') as arquivo:
        linhas = [linha.strip() for linha in arquivo.readlines()]
        i = 0
        while i < len(linhas):
            if linhas[i].startswith(f'Nome Completo: {nome.lower()}'):
                nome_completo = Label(janela, text=f'{linhas[i].title()}', font=('Caimbra', 18), bg="#9AB7D3")
                ra = Label(janela, text=f'{linhas[i+1].upper()}', font=('Caimbra', 18), bg="#9AB7D3")
                curso = Label(janela, text=f'{linhas[i+2].title()}', font=('Caimbra', 18), bg="#9AB7D3")
                turma = Label(janela, text=f"{linhas[i+3].upper()}", font=("Caimbra", 18), bg="#9AB7D3")

                janela.update_idletasks()
                largura_max = max(nome_completo.winfo_reqwidth(), ra.winfo_reqwidth(), curso.winfo_reqwidth(), turma.winfo_reqwidth())

                ## Alinhamento de texto
                x_base = 0.1  

                largura_janela = janela.winfo_width()
                deslocamento = (largura_max / largura_janela) * 0.1  
                ## -------------------
                
                nome_completo.place(relx=x_base + deslocamento, rely=0.25, anchor='w')
                ra.place(relx=x_base + deslocamento, rely=0.35, anchor='w')
                curso.place(relx=x_base + deslocamento, rely=0.45, anchor='w')
                turma.place(relx=x_base + deslocamento, rely=0.55, anchor="w")

                i += 4
            else:
                i += 4

    botao_info = Button(janela, text='Cadastrar Informações', font=('Caimbra', 18, 'bold italic'),
                        command=lambda: info_aluno(nome_capitalized, nome), bg="#2EB82E", fg="white")
    botao_info.place(relx=0.5, rely=0.85, anchor='center')




botao_do_aluno = None # definição de variável global
botao_editar = None # definiição de variável global
def pesquisar_aluno(event):
    global botao_do_aluno, botao_editar
    if botao_do_aluno is not None:
        botao_do_aluno.destroy()
    if botao_editar is not None:
        botao_editar.destroy()
    
    nome_digitado = pesquisa_de_aluno.get().strip().lower()
    if nome_digitado in alunos:
        info = alunos[nome_digitado]
        notaNP1 = float(info['Nota_NP1'])
        notaNP2 = float(info['Nota_NP2'])
        notaPIM = float(info['Nota_PIM'])
        if (notaNP1 * 0.4 + notaNP2 * 0.4 + notaPIM * 0.2) > 7:
            passou = 'ALUNO APROVADO'
        else:
            passou = 'ALUNO RETIDO PARA EXAME'
        botao_do_aluno = Button(janela, text=f"Aluno: {info['Nome']}\n\nNP1: {info['Nota_NP1']}\nNP2: {info['Nota_NP2']}\nPIM: {info['Nota_PIM']}\n\n {passou}", font=('Caimbra', 18))
        botao_do_aluno.place(relx=0.2, rely=0.5, anchor='center')
        botao_editar = Button(janela, text=f"--> Editar {nome_digitado}", font=('Caimbra', 18), command=lambda nome=info['Nome']: editar_aluno(nome), bg="#4682B4", fg="white")
        botao_editar.place(relx=0.7, rely=0.5, anchor='center')
    if nome_digitado not in alunos:
        aviso = Label(janela, text=f'Aluno {nome_digitado.upper()} não encontrado', font=('Caimbra', 18), fg='red', bg="#9AB7D3")
        aviso.place(relx=0.5, rely=0.5, anchor='center')
        aviso.after(1500, aviso.destroy)
    

def mostrar_pesquisa():
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: clicar_alunos(), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text='Insira o nome do aluno que deseja pesquisar: ', font=('Caimbra', 18), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    
    botao_alunos = Button(janela, text='Pesquisar', font=('Caimbra', 18, 'bold'), command=lambda: pesquisar_aluno(None), bg="#4682B4", fg="white")
    botao_alunos.place(relx=0.2, rely=0.3, anchor='center')


    pesquisa_de_aluno.place(relx=0.5, rely=0.3, anchor='center')
    pesquisa_de_aluno.bind('<Return>', pesquisar_aluno)

def clicar_alunos():
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: sistema_escolar(), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text='O que deseja fazer?', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    botao_alunos = Button(janela, text='Pesquisar Aluno', font=('Caimbra', 18, 'bold'), command=mostrar_pesquisa, bg="#4682B4", fg="white")
    botao_alunos.place(relx=0.2, rely=0.3, anchor='center')


#------CRIAÇÃO DO BOTÃO ATIVDADES--------
def lista_atividades(curso, t, materia):
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: pesquisar_materia(curso, t), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text=f'{curso}, {t}\n Selecione a Atividade que deseja realizar: ', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    comeco_y = 0.2
    comeco_x = 0.1
    n_atividade = 1
    
    with open('atividades.txt', 'r', encoding='utf-8') as arquivo:
        linhas = [linha.strip() for linha in arquivo.readlines()]
        
        i = 0
        while i < len(linhas):
            if linhas[i].startswith(f'Curso: {curso}') and linhas[i+1].startswith(f'Turma: {t}') and linhas[i+2].startswith(f'Matéria: {materia}'):
                link = linhas[i+3].split(':', 1)[1].strip()

                if 'docs.google.com/forms' in link:
                    botao_atividade = Button(janela, text=f'Atividade {n_atividade}', font=('Caimbra', 16, 'bold'), command=lambda l=link: webbrowser.open(l if l.startswith('http') else f'https://{l}'), bg="#4682B4", fg="white")
                    botao_atividade.place(relx=0.5, rely=comeco_y + (n_atividade - 1) * comeco_x, anchor='center')
                    n_atividade += 1

            i += 1


def pesquisar_materia(curso, t):
    turma = t.strip().upper()
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: pesquisar_turma(curso), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text='Selecione a Matéria: ', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    comeco_y = 0.2
    comeco_x = 0.1

    for i, materia in enumerate(materias_cursos[turma]):
        botao_materia = Button(janela, text=materia.upper(), font=('Caimbra', 18), command=lambda m=materia: lista_atividades(curso, t, m), bg="#4682B4", fg="white")
        botao_materia.place(relx=0.5, rely=comeco_y + i*comeco_x, anchor='center')


def pesquisar_turma(curso):
    curso = curso.strip().title()
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: pesquisar_atividade(), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")


    Titulo = Label(janela, text='Selecione a Turma que deseja Pesquisar uma Atividade: ', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    comeco_y = 0.2
    comeco_x = 0.1

    for i, turma in enumerate(cursos[curso]):
        botao_turma = Button(janela, text=turma.upper(), font=('Caimbra', 18), command=lambda t = turma: pesquisar_materia(curso, t), bg="#4682B4", fg="white")
        botao_turma.place(relx=0.5, rely=comeco_y + i*comeco_x, anchor='center')



def pesquisar_atividade():
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: clicar_atividades(), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text='Selecione o curso que deseja consultar as Atividades', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    comeco_y = 0.2
    comeco_x = 0.1

    for i, curso in enumerate(lista_cursos):
        botao_curso = Button(janela, text=curso.upper(), font=('Caimbra', 18), command=lambda c = curso: pesquisar_turma(c), bg="#4682B4", fg="white")
        botao_curso.place(relx=0.5, rely=comeco_y + i*comeco_x, anchor='center')


def salvar_atividade(entry_link, curso, t, materia):
    link = entry_link.get().strip()


    if not link:
        aviso = Label(janela, text='Insira um Link válido!!', font=('Caimbra', 18, 'bold'), fg='red', bg="#9AB7D3")
        aviso.place(relx=0.5, rely=0.7, anchor='center')
        aviso.after(2000, aviso.destroy)
        return
    
    if 'docs.google.com/forms' not in link:
        aviso = Label(janela, text='Insira um link válido do Google Forms!!', font=('Caimbra', 18, 'bold'), fg='red', bg="#9AB7D3")
        aviso.place(relx=0.5, rely=0.7, anchor='center')
        aviso.after(2000, aviso.destroy)
        return
    
    if not link.startswith('http'):
        link = 'https://' + link

    with open('atividades.txt', 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'Curso: {curso}\n')
        arquivo.write(f'Turma: {t}\n')
        arquivo.write(f'Matéria: {materia}\n')
        arquivo.write(f'Link: {link}\n')
        arquivo.write(f'---\n')

    confirmar = Label(janela, text='Atividade salva com sucesso!', font=('Caimbra', 18, 'bold'), fg='green', bg="#9AB7D3")
    confirmar.place(relx=0.5, rely=0.7, anchor='center')
    confirmar.after(2000, confirmar.destroy)

    entry_link.delete(0, END)

def upar_atividade(curso, t, materia):
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: turma_clicada(curso, t), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text=f'{curso}, {t}\nInsira o link da Atividade: ', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    entry_link = Entry(janela, width=50, font=('Caimbra', 14))
    entry_link.place(relx=0.5, rely=0.35, anchor='center')

    botao_salvar = Button(janela, text='Salvar', font=('Caimbra', 16, 'bold italic'), command=lambda: salvar_atividade(entry_link, curso, t, materia), bg="#2EB82E", fg="white")
    botao_salvar.place(relx=0.5, rely=0.8, anchor='center')


def turma_clicada(curso, t):
    turma = t.strip().upper()
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: curso_clicado(curso), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text='Selecione a Matéria: ', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')
    comeco_y = 0.2
    comeco_x = 0.1
    for i, materia in enumerate(materias_cursos[turma]):
        botao_materia = Button(janela, text=materia.upper(), font=('Caimbra', 18), command=lambda m=materia: upar_atividade(curso, t, m), bg="#4682B4", fg="white")
        botao_materia.place(relx=0.5, rely=comeco_y + i*comeco_x, anchor='center')


def curso_clicado(curso_nome):
    curso = curso_nome.strip().title()
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: criar_atividade(), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")
    
    Titulo = Label(janela, text='Selecione a Turma que deseja criar uma Atividade: ', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')
    comeco_y = 0.2
    comeco_x = 0.1
    for i, turma in enumerate(cursos[curso]):
        botao_turma = Button(janela, text=turma.upper(), font=('Caimbra', 18), command=lambda t = turma: turma_clicada(curso, t), bg="#4682B4", fg="white")
        botao_turma.place(relx=0.5, rely=comeco_y + i*comeco_x, anchor='center')



def criar_atividade():
    for w in janela.winfo_children():
        w.place_forget()
    
    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: clicar_atividades(), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    titulo_atividades = Label(janela, text='Selecione o curso que deseja criar uma atividade', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    titulo_atividades.place(relx=0.5, rely=0.05, anchor='center')

    comeco_y = 0.2
    comeco_x = 0.1

    for i, curso in enumerate(lista_cursos):
        botao_curso = Button(janela, text=curso.upper(), font=('Caimbra', 18), command=lambda c = curso: curso_clicado(c), bg="#4682B4", fg="white")
        botao_curso.place(relx=0.5, rely=comeco_y + i*comeco_x, anchor='center')

def clicar_atividades():
    for w in janela.winfo_children():
        w.place_forget()
    
    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: sistema_escolar(), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")
    
    Titulo.config = Label(janela, text='O que deseja fazer?', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    
    botao_alunos = Button(janela, text='Pesquisar Atividades', font=('Caimbra', 18, 'bold'), command=pesquisar_atividade, bg="#4682B4", fg="white")
    botao_alunos.place(relx=0.2, rely=0.3, anchor='center')


    botao_atividades = Button(janela, text='Criar Atividade', font=('Caimbra', 18, 'bold'), command=criar_atividade, bg="#4682B4", fg="white")
    botao_atividades.place(relx=0.4, rely=0.3, anchor='center')

#--------- CRIAÇÃO DO BOTÃO TURMAS---------------------
def lista_material(curso, t, materia):
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: materia_clicada(curso, t, materia), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text=f'{curso}, {t}\n Selecione a Aula que deseja acessar: ', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    comeco_y = 0.2
    comeco_x = 0.1
    n_aula = 1
    
    with open('material.txt', 'r', encoding='utf-8') as arquivo:
        linhas = [linha.strip() for linha in arquivo.readlines()]
        
        i = 0
        while i < len(linhas):
            if linhas[i].startswith(f'Curso: {curso}') and linhas[i+1].startswith(f'Turma: {t}') and linhas[i+2].startswith(f'Matéria: {materia}'):
                link = linhas[i+3].split(':', 1)[1].strip()

                if 'drive.google.com/drive/folders' in link:
                    botao_aula = Button(janela, text=f'Aula {n_aula}', font=('Caimbra', 16, 'bold'), command=lambda l=link: webbrowser.open(l if l.startswith('http') else f'https://{l}'), bg="#4682B4", fg="white")
                    botao_aula.place(relx=0.5, rely=comeco_y + (n_aula - 1) * comeco_x, anchor='center')
                    n_aula += 1

            i += 1

def salvar_material(entry_link, curso, t, materia):
    link = entry_link.get().strip()


    if not link:
        aviso = Label(janela, text='Insira um Link válido!!', font=('Caimbra', 18, 'bold'), fg='red', bg="#9AB7D3")
        aviso.place(relx=0.5, rely=0.7, anchor='center')
        aviso.after(2000, aviso.destroy)
        return
    
    if 'drive.google.com/drive/folders' not in link:
        aviso = Label(janela, text='Insira um link válido do Google Drive!!', font=('Caimbra', 18, 'bold'), fg='red', bg="#9AB7D3")
        aviso.place(relx=0.5, rely=0.7, anchor='center')
        aviso.after(2000, aviso.destroy)
        return
    
    if not link.startswith('http'):
        link = 'https://' + link

    with open('material.txt', 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'Curso: {curso}\n')
        arquivo.write(f'Turma: {t}\n')
        arquivo.write(f'Matéria: {materia}\n')
        arquivo.write(f'Link: {link}\n')
        arquivo.write(f'---\n')

    confirmar = Label(janela, text='Material salvo com sucesso!', font=('Caimbra', 18, 'bold'), fg='green', bg="#9AB7D3")
    confirmar.place(relx=0.5, rely=0.7, anchor='center')
    confirmar.after(2000, confirmar.destroy)

    entry_link.delete(0, END)

def criar_material(curso, t, materia):
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: materia_clicada(curso, t, materia), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text=f'{curso}, {t}, {materia}\nInsira o link do Google Drive: ', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    entry_link = Entry(janela, width=50, font=('Caimbra', 14))
    entry_link.place(relx=0.5, rely=0.35, anchor='center')

    botao_salvar = Button(janela, text='Salvar', font=('Caimbra', 16, 'bold italic'), command=lambda: salvar_material(entry_link, curso, t, materia), bg="#2EB82E", fg="white")
    botao_salvar.place(relx=0.5, rely=0.8, anchor='center')


def cadastro_de_aulas(turma, materia, curso):
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: diario(curso, turma, materia), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text='Selecione a aula que deseja verificar: ', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    with open('aulas.txt', 'r', encoding='utf-8') as arquivo:
        linhas = [linha.strip() for linha in arquivo.readlines()]

    encontrado = False
    i = 0
    while i < len(linhas):
        # Evita erro de índice e garante formato de 3 linhas por turma
        if i + 2 < len(linhas) and linhas[i] == turma and linhas[i+1] == materia:
            # Corrige leitura do contador
            contador = int(linhas[i+2].split('=')[1].strip())
            linhas[i+2] = f'atividades = {contador + 1}'
            encontrado = True
            break
        i += 3

    # Se não encontrou a turma/matéria, adiciona no final
    if not encontrado:
        linhas.append(turma)
        linhas.append(materia)
        linhas.append('atividades = 1')

    # Regrava o arquivo completo
    with open('aulas.txt', 'w', encoding='utf-8') as arquivo:
        for linha in linhas:
            arquivo.write(linha + '\n')

    diario(curso, turma, materia)

def carregar_alunos_da_turma(curso, turma):
    alunos_turma = []
    curso_lower = curso.lower()
    turma_lower = turma.lower()
    
    try:
        with open('cadastro.txt', 'r', encoding='utf-8') as arquivo:
            linhas = [linha.strip() for linha in arquivo.readlines()]
    except FileNotFoundError:
        print("Arquivo cadastro.txt não encontrado.")
        return []

    i = 0
    while i < len(linhas):
        if linhas[i].startswith('Nome Completo:'):
            if (i + 3) < len(linhas):
                try:
                    nome_completo = linhas[i].split(':', 1)[1].strip()
                    ra = linhas[i+1].split(':', 1)[1].strip()
                    curso_arquivo = linhas[i+2].split(':', 1)[1].strip().lower()
                    turma_arquivo = linhas[i+3].split(':', 1)[1].strip().lower()

                    if curso_arquivo == curso_lower and turma_arquivo == turma_lower:
                        alunos_turma.append({'nome': nome_completo.title(), 'ra': ra.upper()})
                    
                    i += 4
                except IndexError:
                    i += 1
            else:
                i += 1
        else:
            i += 1
            
    return alunos_turma

def carregar_status_aula(curso, turma, materia, aula_num):
    status_alunos = {}
    linha_aula_chave = f"Curso: {curso.title()}, Turma: {turma.upper()}, Matéria: {materia.upper()}, Aula: {aula_num}"
    arquivo_presenca = 'presenca.txt'

    try:
        with open(arquivo_presenca, 'r', encoding='utf-8') as f:
            linhas = [linha.strip() for linha in f.readlines()]
    except FileNotFoundError:
        return {}

    i = 0
    while i < len(linhas):
        if linhas[i] == linha_aula_chave:
            if (i + 2 < len(linhas)) and linhas[i+1].startswith('Aluno:'):
                try:
                    linha_aluno = linhas[i+1]
                    ra = linha_aluno.split('RA: ')[1].split(',')[0].strip().upper()
                    status = linha_aluno.split('Status: ')[1].strip()
                    status_alunos[ra] = status
                except IndexError:
                    pass
            i += 3
        else:
            i += 1
            
    return status_alunos

def registrar_presenca(nome, ra, curso, turma, materia, aula_num, status):
    linha_aula_chave = f"Curso: {curso.title()}, Turma: {turma.upper()}, Matéria: {materia.upper()}, Aula: {aula_num}"
    linha_aluno_chave = f"Aluno: {nome}, RA: {ra}"
    
    linha_aluno_nova = f"{linha_aluno_chave}, Status: {status}"

    arquivo_presenca = 'presenca.txt'
    linhas_atualizadas = []
    encontrado = False

    try:
        with open(arquivo_presenca, 'r', encoding='utf-8') as f:
            linhas = f.readlines()
    except FileNotFoundError:
        linhas = [] 

    i = 0
    while i < len(linhas):
        linha_aula_atual = linhas[i].strip()

        if linha_aula_atual == linha_aula_chave:
            if (i + 2 < len(linhas)) and linhas[i+1].strip().startswith(linha_aluno_chave):

                encontrado = True

                linhas_atualizadas.append(linhas[i])

                linhas_atualizadas.append(linha_aluno_nova + '\n') 

                linhas_atualizadas.append(linhas[i+2])

                i += 3 
            else:
                linhas_atualizadas.append(linhas[i])
                if (i + 1 < len(linhas)): linhas_atualizadas.append(linhas[i+1])
                if (i + 2 < len(linhas)): linhas_atualizadas.append(linhas[i+2])
                i += 3
        else:
            linhas_atualizadas.append(linhas[i])
            i += 1

    if not encontrado:
        linhas_atualizadas.append(f"{linha_aula_chave}\n")
        linhas_atualizadas.append(f"{linha_aluno_nova}\n")
        linhas_atualizadas.append("---\n")

    with open(arquivo_presenca, 'w', encoding='utf-8') as f:
        f.writelines(linhas_atualizadas)

    print(f"Registro para {nome} salvo com status: {status}")

def atualizar_status_e_salvar(status_label, novo_status, nome, ra, curso, turma, materia, aula_num):
    cor = "green" if novo_status == "Presente" else "red"
    status_label.config(text=novo_status, fg=cor)

    registrar_presenca(nome, ra, curso, turma, materia, aula_num, novo_status)

def mostrar_lista_presenca(curso, t, materia, numero_aula):
    for w in janela.winfo_children():
        w.place_forget()
    
    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: diario(curso, t, materia), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text=f"{curso.title()} - {t.upper()} - {materia.upper()} - Aula {numero_aula}", font=("Caimbra", 16, "bold"), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.1, anchor='center')

    Label(janela, text="Aluno (Nome e RA)", font=("Caimbra", 14, "bold"), bg="#9AB7D3").place(relx=0.25, rely=0.2, anchor='center')
    Label(janela, text="Registrar", font=("Caimbra", 14, "bold"), bg="#9AB7D3").place(relx=0.6, rely=0.2, anchor='center')
    Label(janela, text="Status", font=("Caimbra", 14, "bold"), bg="#9AB7D3").place(relx=0.85, rely=0.2, anchor='center')

    status_salvos = carregar_status_aula(curso, t, materia, numero_aula)

    alunos_da_turma = carregar_alunos_da_turma(curso, t)
    
    if not alunos_da_turma:
        Label(janela, text="Nenhum aluno cadastrado para esta turma.", font=("Caimbra", 16), bg="#9AB7D3", fg="red").place(relx=0.5, rely=0.5, anchor='center')
        return

    rely_inicial = 0.28
    incremento_y = 0.09

    for i, aluno in enumerate(alunos_da_turma):
        rely_atual = rely_inicial + (i * incremento_y)
        
        if rely_atual > 0.9: 
            break 

        nome_ra_label = Label(janela, text=f"{aluno['nome']} (RA: {aluno['ra']})", font=("Caimbra", 12), bg="#9AB7D3")
        nome_ra_label.place(relx=0.05, rely=rely_atual, anchor='w')

        status_atual = status_salvos.get(aluno['ra'].upper(), "") 
        cor_status = "green" if status_atual == "Presente" else "red"
        
        status_label_aluno = Label(janela, text=status_atual, font=("Caimbra", 11, "bold"), bg="#9AB7D3", fg=cor_status)
        status_label_aluno.place(relx=0.85, rely=rely_atual, anchor='center')

        cmd_presente = partial(atualizar_status_e_salvar, status_label_aluno, "Presente", aluno['nome'], aluno['ra'], curso, t, materia, numero_aula)
        
        botao_presenca = Button(janela, text="Presença", font=("Caimbra", 10, "bold"), command=cmd_presente, bg="#2EB82E", fg="white")
        botao_presenca.place(relx=0.55, rely=rely_atual, anchor='center') # Posição X ajustada

        cmd_falta = partial(atualizar_status_e_salvar, status_label_aluno, "Falta", aluno['nome'], aluno['ra'], curso, t, materia, numero_aula)

        botao_falta = Button(janela, text="Falta", font=("Caimbra", 10, "bold"), command=cmd_falta, bg="red", fg="white")
        botao_falta.place(relx=0.7, rely=rely_atual, anchor='center')



def diario(curso, t, materia):
    global nome_completo, alunos, ra_aluno
    for w in janela.winfo_children():
        w.place_forget()

    t = t.lower()
    materia = materia.lower()
    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: materia_clicada(curso, t, materia), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text=f'{curso}, {t}, {materia}\nDiário da Aula', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    base_y = 0.2
    espacamento_y = 0.07
    base_x = 0.25
    espacamento_x = 0.2
    max_por_coluna = 10

    criar_aula = Button(janela, text='Registrar Aula', font=('Caimbra', 18, 'bold italic'), bg="#4682B4", fg="black", command=lambda: cadastro_de_aulas(t, materia, curso))
    criar_aula.place(relx=0.5, rely=0.95, anchor='center')



    with open('aulas.txt', 'r', encoding='utf-8') as arquivo:
        linhas = [linha.strip() for linha in arquivo.readlines()]
        i = 0
        while i < len(linhas):
            if i + 2 < len(linhas) and linhas[i] == t and linhas[i+1] == materia:
                contador = int(linhas[i+2].replace('atividades = ', ''))

                for n in range(1, contador + 1):
                    coluna = (n - 1) // max_por_coluna
                    linha = (n - 1) % max_por_coluna

                    relx = base_x + (coluna * espacamento_x)
                    rely = base_y + (linha * espacamento_y)

                    cmd_aula = partial(mostrar_lista_presenca, curso, t, materia, n)
                    
                    aula = Button(janela, text=f'Aula {n}', font=('Caimbra', 15), bg="#4682B4", fg="black", command=cmd_aula)
                    aula.place(relx=relx, rely=rely, anchor='center')

                break
            i += 3
                    

def materia_clicada(curso, t, materia):
    for w in janela.winfo_children():
        w.place_forget()
    
    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: clicar_materia(curso, t), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text=f"{curso}, {t}, {materia}\nSelecione uma das opções", font=("Caimbra", 18, "bold"), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    botao_criar = Button(janela, text="Criar Material", font=("Caimbra", 18, "bold"), command=lambda: criar_material(curso, t, materia), bg="#4682B4", fg="white")
    botao_criar.place(relx=0.2, rely=0.3, anchor='center')

    botao_consultar = Button(janela, text="Consultar Material", font=("Caimbra", 18, "bold"), command=lambda: lista_material(curso, t, materia), bg="#4682B4", fg="white")
    botao_consultar.place(relx=0.5, rely=0.3, anchor='center')

    botao_diario = Button(janela, text="Diário", font=("Caimbra", 18, "bold"), command=lambda: diario(curso, t, materia), bg="#4682B4", fg="white")
    botao_diario.place(relx=0.8, rely=0.3, anchor='center')


def clicar_materia(curso, t):
    turma = t.strip().upper()
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: clicar_turmas(curso), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text='Selecione a Matéria ', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    comeco_y = 0.2
    comeco_x = 0.1

    for i, materia in enumerate(materias_cursos[turma]):
        botao_materia = Button(janela, text=materia.upper(), font=('Caimbra', 18), command=lambda m=materia: materia_clicada(curso, t, m), bg="#4682B4", fg="white")
        botao_materia.place(relx=0.5, rely=comeco_y + i*comeco_x, anchor='center')

def clicar_turmas(curso):
    curso = curso.strip().title()
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: clicar_cursos(), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text='Selecione a Turma ', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    comeco_y = 0.2
    comeco_x = 0.1

    for i, turma in enumerate(cursos[curso]):
        botao_turma = Button(janela, text=turma.upper(), font=('Caimbra', 18), command=lambda t = turma: clicar_materia(curso, t), bg="#4682B4", fg="white")
        botao_turma.place(relx=0.5, rely=comeco_y + i*comeco_x, anchor='center')

def clicar_cursos():
    for w in janela.winfo_children():
        w.place_forget()

    botao_voltar_login = Button(janela, text=" < ", font=("Caimbra", 16, "bold"), command=lambda: sistema_escolar(), fg="yellow", bg="#4682B4")
    botao_voltar_login.place(relx=0.1, rely=0.05, anchor="w")

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text='Selecione o curso que deseja verificar', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    comeco_y = 0.2
    comeco_x = 0.1

    for i, curso in enumerate(lista_cursos):
        botao_curso = Button(janela, text=curso.upper(), font=('Caimbra', 18), command=lambda c = curso: clicar_turmas(c), bg="#4682B4", fg="white")
        botao_curso.place(relx=0.5, rely=comeco_y + i*comeco_x, anchor='center')



#-------- BOTÕES DA HUD PRINCIPAL E SISTEMA ESCOLAR---------

#Página do sistema escolar
def sistema_escolar():
    for w in janela.winfo_children():
        w.place_forget()

    botao_sair = Button(janela, text="Sair", font=("Caimbra", 16, "bold"), command=lambda: voltar_janela_principal(), bg="red", fg="white")
    botao_sair.place(relx=0.9, rely=0.05, anchor="w")

    Titulo = Label(janela, text='Seja bem-vindo ao teste de Sistema Escolar', font=('Caimbra', 18, 'bold'), bg="#9AB7D3")
    Titulo.place(relx=0.5, rely=0.05, anchor='center')

    botao_alunos = Button(janela, text='Alunos', font=('Caimbra', 20, 'bold'), command=clicar_alunos, bg="#4682B4", fg="white")
    botao_alunos.place(relx=0.2, rely=0.3, anchor='center')

    botao_atividades = Button(janela, text='Atividades', font=('Caimbra', 20, 'bold'), command=clicar_atividades, bg="#4682B4", fg="white")
    botao_atividades.place(relx=0.5, rely=0.3, anchor='center')

    botao_turmas = Button(janela, text='Turmas', font=('Caimbra', 20, 'bold'), command=lambda: clicar_cursos(), bg="#4682B4", fg="white")
    botao_turmas.place(relx=0.8, rely=0.3, anchor='center')

botao_professor = Button(janela, text="Professor", font=("Caimbra", 18, "bold"), command=lambda: login_professor(), bg="#4682B4", fg="black")
botao_professor.place(relx=0.3, rely=0.4)

botao_aluno = Button(janela, text="Aluno", font=("Caimbra", 18, "bold"), command=lambda: login_aluno(), bg="#4682B4", fg="black")
botao_aluno.place(relx=0.6, rely=0.4)


#Executa o código se tudo tiver certo e nada tiver errado benzaDeus
janela.mainloop()