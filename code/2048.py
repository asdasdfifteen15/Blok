#2048
import tkinter as T
import random
#初始化游戏
#必要变量
a=[[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]]
num=['  0  ','  1  ',\
     '  2  ','  4  ',\
     '  8  ',' 16  ',\
     ' 32  ',' 64  ',\
     ' 128 ',' 256 ',\
     ' 512 ','1024 ',\
     '2048 ','4096 ',\
     '8192 ','16384',\
     '32768','65536',\
     ]
color=['#ffffff','#ff3333',\
       '#fffd99','#99ffaa',\
       '#99ffed','#80c6ff',\
       '#b599ff','#ff99ef',\
       '#ff9999','#ffdc99',\
       '#a9ff80','#00b38d',\
       '#ad66ff','#bfb1cf',\
       '#77aa8e','#833c86',\
       ]
#创建窗口
win=T.Tk()
win.title(string="2048")
T.Label(win,text="加到2048！").pack()
gm=T.Frame(win)
gm.pack()
#刷新游戏
def res():
    global gm,a
    #新建新的内容
    tx=random.randint(0,3)
    ty=random.randint(0,3)
    while a[tx][ty]!=0:
        tx=random.randint(0,3)
        ty=random.randint(0,3)
    a[tx][ty]=random.choice([1,2])
    #将场景打印到窗体
    for i in range(0,4):
        for j in range(0,4):
            T.Button(gm,text=num[a[i][j]],background=color[a[i][j]]).grid(row=i,column=j)
            #玩家是否胜利
            if a[i][j]==15:
                T.Label(text="你成功了！！",font=("TkDefaultFont",36,"bold")).pack()
                win.unbind("<Up>")
                win.unbind("<Down>")
                win.unbind("<Left>")
                win.unbind("<Right>")
            
                
def new(node):
    global a
    if node=='left':
        for i in (0,1,2,3):
            for j in (1,2,3):
                p=i
                q=j
                while a[p][q-1]==0 and q!=0:
                    a[p][q-1]=a[p][q]
                    a[p][q]=0
                    q-=1
    
    elif node=='right':
        for i in (0,1,2,3):
            for j in (2,1,0):
                p=i
                q=j
                while a[p][q+1]==0 and q!=3:
                    a[p][q+1]=a[p][q]
                    a[p][q]=0
                    q+=1
    
    elif node=='up':
        for i in (1,2,3):
            for j in (0,1,2,3):
                p=i
                q=j
                while a[p-1][q]==0 and p!=0:
                    a[p-1][q]=a[p][q]
                    a[p][q]=0
                    p-=1
    
    elif node=='down':
        for i in (2,1,0):
            for j in (0,1,2,3):
                p=i
                q=j
                while a[p+1][q]==0 and p!=3:
                    a[p+1][q]=a[p][q]
                    a[p][q]=0
                    p+=1
    
    

def left(Event):
    global a
    new('left')
    for i in (0,1,2,3):
        for j in (0,1,2):
            if a[i][j]==a[i][j+1] and a[i][j]!=0:
                a[i][j]+=1
                a[i][j+1]=0
    new('left')
    res()

def right(Event):
    global a
    new('right')
    for i in (0,1,2,3):
        for j in (3,2,1):
            if a[i][j]==a[i][j-1] and a[i][j]!=0:
                a[i][j]+=1
                a[i][j-1]=0
    new('right')
    res()


def up(Event):
    global a
    new('up')
    for i in (0,1,2):
        for j in (0,1,2,3):
            if a[i][j]==a[i+1][j] and a[i][j]!=0:
                a[i][j]+=1
                a[i+1][j]=0
    new('up')
    res()


def down(Event):
    global a
    new('down')
    for i in (3,2,1):
        for j in (0,1,2,3):
            if a[i][j]==a[i-1][j] and a[i][j]!=0:
                a[i][j]+=1
                a[i-1][j]=0
    new('down')
    res()





T.Label(win,text="""使用方向键来移动，当两个相同的元素相撞时，就会合成""").pack()
a[random.randint(0,3)][random.randint(0,3)]=1
win.bind("<Left>",left)
win.bind("<Right>",right)
win.bind("<Up>",up)
win.bind("<Down>",down)


res()
win.mainloop()
