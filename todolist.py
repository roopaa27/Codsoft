from tkinter import *
def add_tolist():
    task = task_entry.get()
    print(task)
    task_list.insert(END,task)
    task_entry.delete(0,END)
def selected(event):
    task_entry.delete(0, END)
    try:  # executes only when a task is selected
        index = task_list.curselection()[0]
        task = task_list.get(index)
        task_entry.insert(0, task)
        update_button.pack(side=LEFT, padx=5)
        delete_button.pack(side=LEFT, padx=5)
    except IndexError:
        update_button.pack_forget()
        delete_button.pack_forget()
def update_task():
    try:
        index = task_list.curselection()[0]
    except IndexError:
        return
    new_text = task_entry.get().strip()  
    if not new_text:  
        return
    task_list.delete(index)     # remove old task
    task_list.insert(index, new_text)
    task_entry.delete(0, END)        
    update_button.pack_forget()
    delete_button.pack_forget()
def delete_task():
    try:
        index = task_list.curselection()[0]
        
        task_list.delete(index)    
        task_entry.delete(0, END) 
        
        update_button.pack_forget() # hide the buttons
        delete_button.pack_forget()
    except IndexError:
        pass  
            
    
    
window = Tk()
window.geometry("500x550")
window.title("To-Do List")
window.config(bg="#FCF55F")
title = Label(window,text="To-Do List",font=("Ink Free",25,"bold"),fg="black",bg="#FCF55F")
title.pack()
main_frame = Frame(window)
main_frame.pack()
task_label = Label(main_frame,text="Enter your task:",font=("Ink Free",17,"bold"),fg="black",pady=10)
task_label.pack()
task_entry = Entry(main_frame,font=("Ink Free",15,"bold"),width=30)
task_entry.pack(pady=(10,10))
task_list = Listbox(main_frame,font=("Ink Free",15,"bold"),width=30)
task_list.pack()

task_list.bind("<<ListboxSelect>>",selected) #its a virtual event which calls the function when a item in list is selected
add_button = Button(main_frame,text="add",command = add_tolist,font=("Ink Free",15,"bold"),fg="black",bg="#FBFBF7",width=10)
add_button.pack(side=BOTTOM,pady=(10,10))
button_frame = Frame(window,bg = "#FCF55F",width=500,height=200)
button_frame.pack()
update_button=Button(button_frame,text="update",command=update_task,font=("Ink Free",15,"bold"),fg="black",bg="#FBFBF7",width=10)
delete_button = Button(button_frame,text="delete",command=delete_task,font=("Ink Free",15,"bold"),fg="black",bg="#FBFBF7",width=10)
update_button.pack_forget()
delete_button.pack_forget()
window.mainloop()