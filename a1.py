from tkinter import *
from tkinter.filedialog import askopenfilename,asksaveasfilename
window=Tk()
window.title("Text Editor")
window.geometry("600x600")
window.rowconfigure(0,minsize=800,weight=1)
window.columnconfigure(1,minsize=800,weight=1)

def open_file():
    filepath = askopenfilename(filetypes=[("Text Files", "*.txt"), ("All Files","*.*")])
    if not filepath:
       return
    text_edit.delete(1.0,END)
    with open(filepath,"r") as input_file:
      text=input_file.read()
      text_edit.insert(END,text)
      input_file.close()
      window.title(filepath)

def save_file():
   filepath = asksaveasfilename(defaultextension="txt",filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],)
   if not filepath:
      return
   with open(filepath,"w")as output_file:
       text=text_edit.get(1.0,END)
       output_file.write(text)
       window.title(filepath)
   
text_edit=Text(window)
frBtn=Frame(window,relief=RAISED,bd=2)
btn_open=Button(frBtn,text="OPEN",command=open_file)
btn_save=Button(frBtn,text="Save As",command=save_file)
btn_save.grid(row=0,column=0,sticky="ew")
btn_open.grid(row=1,column=0,sticky="ew")
frBtn.grid(row=0,column=0,sticky="ns")
text_edit.grid(row=0,column=1,sticky="nsew")
window.mainloop()


