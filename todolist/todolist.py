from tkinter import *
import json
import os
def load_tasks():#load the tasks from tasks.json to make the before tasks viewed
    if os.path.exists("todolist/tasks.json"):
        try:
            with open("todolist/tasks.json","r")as file:
                tasks = json.load(file)
                for task in tasks:
                    task_list.insert(END,task)
                    task_entry.delete(0,END)
        except (json.JSONDecodeError):  #if file has an error then the empty list will be present
            pass
def save_tasks():
    #saving all the tasks from listbox to json 
    tasks = list(task_list.get(0,END))
    try:
        with open("todolist/tasks.json","w")as file:
            json.dump(tasks,file)
            
    except IOError:#io error because we are writing into the file only if it exists
        pass
def add_tolist():
    task = task_entry.get()

    task_list.insert(END,task)
    task_entry.delete(0,END)
    save_tasks()
    
def press_enter(event):
    add_tolist() 
    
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
    save_tasks()
    
def delete_task():
    try:
        index = task_list.curselection()[0]
        
        task_list.delete(index)    
        task_entry.delete(0, END) 
        
        update_button.pack_forget() # hide the buttons
        delete_button.pack_forget()
    except IndexError:
        pass  
    save_tasks()
            
    
    
window = Tk()
window.geometry("500x600")
list_image = PhotoImage(file="todolist/list.png")
window.iconphoto(False,list_image)
window.title("To-Do List")
window.config(bg="#FCF55F")


title = Label(window,text="To-Do List",font=("Ink Free",25,"bold"),fg="black",bg="#FCF55F")
title.pack(pady=(30,10))

main_frame = Frame(window)
main_frame.pack()

task_label = Label(main_frame,text="Enter your task:",font=("Ink Free",17,"bold"),fg="black",pady=10)
task_label.pack()

task_entry = Entry(main_frame,font=("Ink Free",15,"bold"),width=30)
task_entry.pack(pady=(10,10))
task_entry.bind("<Return>",press_enter)#return because keypress for Enter

task_list = Listbox(main_frame,font=("Ink Free",15,"bold"),width=30)
task_list.pack(fill=BOTH,expand = True,pady=(10,10))
load_tasks()#why here because this ensures the tasks are loaded only when task)list widget is created

task_list.bind("<<ListboxSelect>>",selected) #its a virtual event which calls the function when a item in list is selected

add_button = Button(main_frame,text="add",command = add_tolist,font=("Ink Free",15,"bold"),fg="black",bg="#FBFBF7",width=10)
add_button.pack(side=BOTTOM,pady=(10,10))


button_frame = Frame(window,bg = "#FCF55F",width=500,height=200)
button_frame.pack(pady=(10,10))

update_button=Button(button_frame,text="update",command=update_task,font=("Ink Free",15,"bold"),fg="black",bg="#FBFBF7",width=10)

delete_button = Button(button_frame,text="delete",command=delete_task,font=("Ink Free",15,"bold"),fg="black",bg="#FBFBF7",width=10)

update_button.pack_forget()
delete_button.pack_forget()


window.mainloop()