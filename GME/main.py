from tkinter import*
from tkinter import Tk, StringVar, ttk
from PIL import Image, ImageTk
from tkcalendar import Calendar, DateEntry
from datetime import date
from datetime import datetime
from pytz import timezone

#cores
co0 = "#2e2d2b" # Preto
co1 = "#feffff" # Branco
co2 = "#4fa882" # Verde
co3 = "#38576b" # Valor
co4 = "#403d3d" # Letra
co5 = "#e06636" # Profit
co6 = "#038cfc" # Azul
co7 = "#3fbfb9" # Verde
co8 = "#263238" # + Verde
co9 = "#e9edf5" # + Verde

janela = Tk() 
janela.title('GME')
janela.geometry('900x600')
janela.configure(background = co9)
janela.resizable(width=TRUE, height=TRUE) #Em falso ele trava a opção de ampliação da janela


style = ttk.Style(janela)
style.theme_use("clam")

frameCima = Frame (janela, width = 1043 , height = 50, bg = co1, relief = FLAT)
frameCima.grid (row = 0, column = 0)

frameMeio = Frame (janela, width = 1043 , height = 303, bg = co1, pady = 20, relief = FLAT)
frameMeio.grid (row = 1, column = 0, pady = 1, padx = 0, sticky =NSEW)

frameBaixo = Frame (janela, width = 1043 , height = 300, bg = co1, relief = FLAT)
frameBaixo.grid (row = 2, column = 0, pady = 0, padx = 1, sticky =NSEW)

#Frame de cima
app_img = Image.open('inventario.png')
app_img = app_img.resize((45,45))
app_img = ImageTk.PhotoImage(app_img)
app_logo = Label(frameCima, image = app_img, text = 'GME - Gestão de Manutenção de Equipamentos', width = 900, compound = LEFT, relief = RAISED, anchor = NW, font = ('Verdana 20 bold'), bg = co1, fg = co4)
app_logo.place(x=0, y=0)

#Frame do meio
l_cli = Label(frameMeio, text= 'Cliente', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_cli.place(x=10, y=10)
e_cli = Entry(frameMeio, width = 30, justify = 'left', relief = SOLID)
e_cli.place(x=130, y=11)


l_equip = Label(frameMeio, text= 'Equipamento', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_equip.place(x=10, y=40)
e_equip = Entry(frameMeio, width = 30, justify = 'left', relief = SOLID)
e_equip.place(x=130, y=41)


l_marc = Label(frameMeio, text= 'Marca', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_marc.place(x=10, y=70)
e_marc = Entry(frameMeio, width = 30, justify = 'left', relief = SOLID)
e_marc.place(x=130, y=71)


l_serial = Label(frameMeio, text= 'Número de Série', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_serial.place(x=10, y=100)
e_serial = Entry(frameMeio, width = 30, justify = 'left', relief = SOLID)
e_serial.place(x=130, y=101)


l_desc = Label(frameMeio, text= 'Descrição', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_desc.place(x=10, y=130)
e_desc = Entry(frameMeio, width = 30, justify = 'left', relief = SOLID)
e_desc.place(x=130, y=131)


l_receb = Label(frameMeio, text= 'Recebimento', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_receb.place(x=10, y=160)
e_receb = DateEntry(frameMeio, width = 12,background = 'darkblue',bordewidth = 2, year = 2024)
e_receb.place(x=130, y=161)


l_prev = Label(frameMeio, text= 'Previsão', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_prev.place(x=10, y=190)
e_prev = DateEntry(frameMeio, width = 12,background = 'darkblue',bordewidth = 2, year = 2024)
e_prev.place(x=130, y=191)


l_serv = Label(frameMeio, text= 'Valor de Serviços', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_serv.place(x=10, y=220)
e_serv = Entry(frameMeio, width = 30, justify = 'left', relief = SOLID)
e_serv.place(x=130, y=221)


l_pec = Label(frameMeio, text= 'Valor de Peças', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_pec.place(x=10, y=250)
e_pec = Entry(frameMeio, width = 30, justify = 'left', relief = SOLID)
e_pec.place(x=130, y=251)

l_tec = Label(frameMeio, text= 'Técnico Executante', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_tec.place(x=340, y=10)
e_tec = Entry(frameMeio, width = 30, justify = 'left', relief = SOLID)
e_tec.place(x=470, y=11)

l_receb_hora = Label(frameMeio, text= 'Hora Recebimento', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_receb_hora.place(x=340, y=40)
e_receb_hora = Entry(frameMeio, width = 10, justify = 'left', relief = SOLID)
e_receb_hora.place(x=470, y=41)

l_prev_hora = Label(frameMeio, text= 'Hora Previsão', height = 1, anchor = NW, font = ('Ivy 10 bold '), bg = co1, fg = co4)
l_prev_hora.place(x=340, y=70)
e_prev_hora = Entry(frameMeio, width = 10, justify = 'left', relief = SOLID)
e_prev_hora.place(x=470, y=71)

#Criando Botões
img_add = Image.open('add.png')
img_add = img_add.resize((20,20))
img_add = ImageTk.PhotoImage(img_add)
b_inserir = Button (frameMeio, image = img_add, width = 190, text = '  Salvar Ordem de Serviço '.upper(), compound = LEFT, anchor = NW, overrelief =RIDGE, font = ('Ivy 8 bold'), bg = co1, fg = co0)
b_inserir.place (x=690, y=245)



img_del = Image.open('delete.png')
img_del = img_del.resize((20,20))
img_del= ImageTk.PhotoImage(img_del)
b_inserir = Button (frameMeio, image = img_del, width = 95, text = '  Deletar'.upper(), compound = LEFT, anchor = NW, overrelief =RIDGE, font = ('Ivy 8 bold'), bg = co1, fg = co0)
b_inserir.place (x=560, y=245)

#Labels
l_total = Label(frameMeio, text= '',width = 14, height = 2, anchor = CENTER, font = ('Ivy 17 bold '), bg = co7, fg = co1)
l_total.place(x=700, y=50)

l_total_ = Label(frameMeio, text= '  Valor da Ordem de Serviço :  ', height = 1, anchor = CENTER, font = ('Ivy 10 bold '), bg = co7, fg = co1)
l_total_.place(x=700, y=50)

l_os = Label(frameMeio, text= 'Nº OS:                            ', height = 1, anchor = CENTER, font = ('Ivy 10 bold '), bg = co7, fg = co1)
l_os.place(x=730, y=10)

#criando tabela de pesquisa rapida

tabela_head = ['#Item','Cliente', 'Equipamento', 'Marca', 'Número de Série', 'Descrição','Data de Recebimento', 'Previsão de Saída','Valor total', 'Técnico Executante']

lista_itens = []

global tree

tree = ttk.Treeview(frameBaixo, selectmode="extended",columns=tabela_head, show="headings")

vsb = ttk.Scrollbar(frameBaixo, orient="vertical", command=tree.yview)

hsb = ttk.Scrollbar(frameBaixo, orient="horizontal", command=tree.xview)

tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
tree.grid(column=0, row=0, sticky='nsew')
vsb.grid(column=1, row=0, sticky='ns')
hsb.grid(column=0, row=1, sticky='ew')
frameBaixo.grid_rowconfigure(0, weight=12)

hd=['center', 'center', 'center', 'center', 'center', 'center', 'center', 'center', 'center', 'center']
h=[40, 150, 150, 130, 130, 180, 130, 130, 120, 120]
n=0

#inserindo itens na tabela
for col in tabela_head:
    tree.heading(col, text=col.title(), anchor=CENTER)
    tree.column(col, width=h[n],anchor=hd[n])
    n+=1
    for item in lista_itens:
        tree.insert('', 'end', values=item)


'''quantidade = [8888,88]

for iten in lista_itens:
    quantidade.append(iten[6])

Total_valor = sum(quantidade)
Total_itens = len(quantidade)                               neste setor precisamos criar um meio de gerar uma os automatica e fazer a soma do valor da compra

l_total['text'] = 'R$ {:,.2f}'.format(Total_valor)
l_qtd['text'] = Total_itens'''


janela.mainloop()
