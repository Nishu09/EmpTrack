import tkinter as tk
import json
from tkinter import ttk
from tkinter import messagebox




root=tk.Tk()
root.title('EmpTrack')
root.geometry('400x500')


def clear():
    for widget in root.winfo_children():
        widget.destroy()


def add_emp(emp_data):

    try:
        with open('EmpData.json', 'r') as json_file:
            data=json.load(json_file)

    except:
        data=[]
    
    data.append(emp_data)
    with open('EmpData.json', 'w') as json_file:
        json.dump(data, json_file)
    print(emp_data)


def main_page():

    l1=tk.Label(text='EmpTrack', font=('arial', '14'), pady='15')
    l1.pack()

    b1=tk.Button(text='List of existing employees', font=('arial', '12'), command=emplist)
    b1.pack(pady=10)

    b2=tk.Button(text='Add New Employee', font=('arial', '12'), command=addemp_page)
    b2.pack(pady=10)

    b3=tk.Button(text='Delete Employee', font=('arial', '13'), command=delete_page)
    b3.pack(pady=10)

def emplist():

    clear()
    with open('EmpData.json', 'r') as file:
        data=json.load(file)
    
    l_1=tk.Listbox(font=('arial','13'), height=20, width=50)
    l_1.pack()

    for i,emp in enumerate(data):
        text=f'{i+1}.) {emp['name']},   {emp['age']} yo ,   {emp['gender']}'
        l_1.insert(tk.END, text)

    def back():
        clear()
        main_page()

    b1=tk.Button(text='Back', font=('arial', '13'), command=back)
    b1.pack(pady=10)
    




def addemp_page():
    clear()
    l_1=tk.Label(text='Name of Employee : ', font=('arial', '13'))
    l_1.grid(column=1, row=1, pady=12)

    e_1=tk.Entry(font=('arial','13'))
    e_1.grid(column=2, row=1)
    e_1.focus_set()
    e_1.bind('<Return>', lambda e: e_1.tk_focusNext().focus())

    l_2=tk.Label(text='Age : ', font=('arial', '13'))
    l_2.grid(column=1, row=2)

    e_2=tk.Entry(font=('arial','13'))
    e_2.grid(column=2,row=2)
    e_2.bind('<Return>', lambda e: e_2.tk_focusNext().focus())

    l_3=tk.Label(text='Gender', font=('arial', '13'))
    l_3.grid(column=1, row=3,pady=12)

    gender=['Male', 'Female', 'Other']
    s_1=ttk.Combobox(values=gender, font=('arial', '13'))
    s_1.grid(column=2, row=3)
    s_1.bind('<Return>', lambda e : s_1.tk_focusNext().focus())

    

    def submit():
        
        name=e_1.get()
        age=e_2.get()
        gender=s_1.get()
        emp_data={'name' : name,'age' : age,'gender' : gender}
        add_emp(emp_data)
        messagebox.showinfo('Message','New Employee Details has been added')
        b_2.focus_set()


    def submit_event(event):
        submit()
        


    b_1=tk.Button(text='Add Employee', font=('arial', '13'), command=submit)
    b_1.grid(column=1, row=4, pady=10)
    b_1.bind('<Return>', submit_event)


    def clear_emp_data():
        e_1.delete(0, tk.END)
        e_2.delete(0, tk.END)
        s_1.set('')
        e_1.focus_set()

    b_2=tk.Button(text='Clear Data', font=('arial', '13'), command=clear_emp_data)
    b_2.grid(column=2, row=4)

    def back():
        clear()
        main_page()

    b_3=tk.Button(text='Back', font=('arial', '13'),command=back)
    b_3.grid(column=1, row=5)


def delete_page():
    clear()

    var_list=[]

    l1=tk.Label(text='Select the employee you wish to delete', font=('arial', '13'))
    l1.grid(column=1, row=1, columnspan=2, pady=10)

    f1=tk.Frame(root)
    f1.grid(column=1, row=2)

    with open('EmpData.json', 'r') as file:
        data=json.load(file)

    # for i in range(2):
    for j, emp in enumerate(data):
        var=tk.IntVar()

        t1=tk.Checkbutton(f1, variable=var)
        t1.grid(column=1, row=j, pady=5)

            
        l1=tk.Label(f1, text=f'{emp['name']}', font=('arial', '13'))
        l1.grid(column=2, row=j)

        var_list.append((emp,var))
    


    def back():
        clear()
        main_page()

    def delete_emp():
        new_data=[]
        for emp, var in var_list:
            if var.get()==0:
                new_data.append(emp)


        with open('EmpData.json', 'w') as file:
            json.dump(new_data, file)

        clear()
        delete_page()


        
    b1=tk.Button(root, text='Delete', font=('arial', '13'),command=delete_emp)
    b1.grid(column=2, row=3, pady=10)

    b2=tk.Button(root, text='Back', font=('arial', '13'), command=back)
    b2.grid(column=1, row=3, pady=10)



main_page()

root.mainloop()