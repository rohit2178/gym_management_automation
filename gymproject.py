import sqlite3
import time
from tkinter import Tk,Button,Frame,Label,Entry,messagebox,Toplevel,ttk
from tkcalendar import Calendar
from tkinter import *
import gmail
import sqlite3
from tkinter import *
from gyminfo2 import genrate,genrate2
import re

genrate()
genrate2()

# --- Paste after imports ---











#main_frame time display
def show_dt():
    dt=time.strftime("%d-%m-%Y %H:%M:%S")
    dt_lbl.configure(text=dt)
    root.after(1000, show_dt)   

#add_member_frame time display
def show_dt1():
    dt1=time.strftime("%d-%m-%Y %H:%M:%S")
    dt1_lbl.configure(text=dt1)
    root.after(1000, show_dt1)   

#view_members time display
def show_dt2():
    dt2=time.strftime("%d-%m-%Y %H:%M:%S")
    dt2_lbl.configure(text=dt2)
    root.after(1000, show_dt2)  

#fee_submission time display
def show_dt3():
    dt3=time.strftime("%d-%m-%Y %H:%M:%S")
    dt3_lbl.configure(text=dt3)
    root.after(1000, show_dt3)      


def clear_fields():
    add_name_entry.delete(0, 'end')
    add_email_entry.delete(0, 'end')
    add_phone_entry.delete(0, 'end')
    add_age_entry.delete(0, 'end')
    add_join_date_entry.delete(0, 'end')

# search member details function

def srch_mem():
    global search_btn, srch_entry, srch_entry2, srch_lbl, srch_lbl2

    srch_lbl = Label(view_member, text="NAME", font=("Arial", 20, "bold"), bg="green")
    srch_lbl.place(relx=0.3, rely=0.05)

    search_btn = Button(view_member, text="🔍", font=("Arial", 16, "bold"), bg="white",command=srch_nxt)
    search_btn.place(relx=0.82, rely=0.1)

    srch_lbl2 = Label(view_member, text="PHONE", font=("Arial", 20, "bold"), bg="green")
    srch_lbl2.place(relx=0.6, rely=0.05)

    srch_entry = Entry(view_member, font=("Arial",20,"bold"),bd=5,width=20)
    srch_entry.place(relx=0.3, rely=0.1)

    srch_entry2 = Entry(view_member, font=("Arial", 20, "bold"), bd=5, width=20)

    srch_entry2.place(relx=0.6, rely=0.1)


def hide_search_results():

    search_btn.place_forget()
    srch_entry.place_forget()
    srch_entry2.place_forget()
    srch_lbl.place_forget()
    srch_lbl2.place_forget()    

def srch_nxt():
    global mini_frame
    # Clear previous widgets
    for widget in mini_frame.winfo_children():
        widget.destroy()

    search_term1 = srch_entry.get().strip().upper()
    search_term2 = srch_entry2.get().strip()

    # Validate input first
    if search_term1 == "" and search_term2 == "":
        messagebox.showerror("Error", "Please enter a member name or ID to search")
        return

    match=re.fullmatch(r'[6-9][0-9]{9}', search_term2)
    if not match:
        messagebox.showerror("Error", "Invalid phone number")
        return

    # Create Treeview
    tree = ttk.Treeview(mini_frame, columns=("A", "B", "C", "D", "E", "F"), show="headings")
    tree.heading("A", text="ID")
    tree.heading("B", text="NAME")
    tree.heading("C", text="AMOUNT")
    tree.heading("D", text="START DATE")
    tree.heading("E", text="END DATE")
    tree.heading("F", text="SUB.DATE")

    # Column formatting
    tree.column("A", width=150, anchor="center")
    tree.column("B", width=200, anchor="center")
    tree.column("C", width=120, anchor="center")
    tree.column("D", width=150, anchor="center")
    tree.column("E", width=150, anchor="center")
    tree.column("F", width=150, anchor="center")

    # Scrollbar
    scrollbar = Scrollbar(mini_frame, orient=VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)
    tree.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.pack(side=RIGHT, fill=Y)

    # Fetch data
    conobj = sqlite3.connect('gym.sqlite')
    cursor = conobj.cursor()
    query = '''
        SELECT m.id, m.name, fr.amount, fr.start_date, fr.end_date, fr.submission_date
        FROM members m
        JOIN fee_records fr ON m.phone = fr.phone
        WHERE m.name = ? OR m.phone = ?
    '''
    cursor.execute(query, (search_term1, search_term2))
    result = cursor.fetchall()
    conobj.close()

    # Show results
    if not result:
        messagebox.showinfo("Not Found", "No member found with the given NAME or PHONE")
    else:
        for row in result:
            tree.insert("", "end", values=row)
    srch_entry.delete(0, 'end')
    srch_entry2.delete(0, 'end')

    hide_search_results()

   

# Function to clear all fields in the add member frame
def add_member_click():
   main_frame.place_forget()
   add_member_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

def back_to_main():
    add_member_frame.place_forget()
    main_frame.place(relx=0, rely=0, relwidth=1, relheight=1)
    clear_fields()

def show_calendar(entry_field):
    def select_date():
        selected_date = cal.get_date()
        entry_field.delete(0, 'end')
        entry_field.insert(0, selected_date)
        top.destroy()

    top = Toplevel(root)
    top.grab_set()
    cal = Calendar(top, selectmode='day', date_pattern='yyyy-mm-dd')
    cal.pack(pady=10)
    Button(top, text="Select", font=("Arial", 14, "bold"), command=select_date).pack()

def save_click():
   
    name = add_name_entry.get().upper().strip()
    email = add_email_entry.get().strip()
    phone = add_phone_entry.get().strip()
    age = add_age_entry.get().strip()
    join_date = add_join_date_entry.get().strip()

    if name == "" or email == "" or phone == "" or age == "" or join_date == "":
        messagebox.showerror("Error", "All fields are required")
        return

    if len(phone) != 10 or not phone.isdigit():
        messagebox.showerror("Error", "Invalid phone number")
        return

    conobj = sqlite3.connect('gym.sqlite')
    cursor = conobj.cursor()

    # Check if member already exists (based on composite key)
    cursor.execute('''
        SELECT id FROM members
        WHERE name = ? AND phone = ? AND email = ?
    ''', (name, phone, email))
    existing_member = cursor.fetchone()

    if existing_member:
        messagebox.showerror("Error", "Member already exists with the same Name, Phone, and Email")
        add_email_entry.delete(0, 'end')
        add_phone_entry.delete(0, 'end')
        add_age_entry.delete(0, 'end')
        add_join_date_entry.delete(0, 'end')
        add_name_entry.delete(0, 'end')

        conobj.close()
        return

    # Insert new member
    query = '''INSERT INTO members VALUES (?,?,?,?,?,?)'''
    cursor.execute(query, (None, name, email, phone, age, join_date))
    member_id = cursor.lastrowid
    conobj.commit()
    conobj.close()

    # Send email notification
    # Change the email and app password for your use
    email_id = "kumarrohitkumar9271@gmail.com"
    app_pass = "kjxbckjbkjbvllaskc"
    con = gmail.GMail(email_id, app_pass)
    sub = "Congrates😊, Account opened successfully"
    utext = f"""Hello {name},
Welcome to IAFC GYM
Your member ID is {member_id}
Your phone number is {phone}
Your age is {age}
Thanks for joining us on {join_date}
"""
    msg = gmail.Message(to=email, subject=sub, text=utext)
    con.send(msg)
    print("Mail sent successfully")

    messagebox.showinfo("Success", "Member added successfully")

    # Clear input fields
    add_email_entry.delete(0, 'end')
    add_phone_entry.delete(0, 'end')
    add_age_entry.delete(0, 'end')
    add_join_date_entry.delete(0, 'end')
    add_name_entry.delete(0, 'end')



def clear_fields_fee():
    fee_name_entry.delete(0, 'end')
    fee_phone_entry.delete(0, 'end')
    amount_entry.delete(0, 'end')
    fee_start_entry.delete(0, 'end')
    fee_end_entry.delete(0, 'end')
    submis_entry.delete(0, 'end')


def save_fee():
    name=fee_name_entry.get().upper().strip()
    phone=fee_phone_entry.get().strip()
    amount=amount_entry.get().strip()
    start_date=fee_start_entry.get().strip()
    end_date=fee_end_entry.get().strip()
    submission_date=submis_entry.get().strip()

    if name=="" or phone=="" or amount=="" or start_date=="" or end_date=="" or submission_date=="":
        messagebox.showerror("Error","All fields are required")
        return
    else:
        # Here you can add code to save the fee details to a database or file
        conobj=sqlite3.connect('gym.sqlite')
        cursor=conobj.cursor()
        query='''select email from members where phone=? and name=?'''
        cursor.execute(query,(phone,name))
        result=cursor.fetchone()
        if result is None:
            messagebox.showerror("Error","Member not found")
            clear_fields_fee()
            conobj.close()
            return
        # If member exists, proceed with fee submission
        email=result[0]
        query='''insert into fee_records values(?,?,?,?,?,?)'''
        cursor.execute(query,(name,phone,amount,start_date,end_date,submission_date)) 
    
        conobj.commit()
        conobj.close()
        # Change the email and app password for your use
        email_id="kumarrohitkumar9271@gmail.com"
        app_pass="kjfeibfijebijeef"
        con=gmail.GMail(email_id,app_pass)
        sub="Congrates😊,Fee Received – Thank You!"
        utext =f"""Dear {name},
      Thank you for submitting your gym fee. We have successfully received
       the payment of ₹{amount} for the period {start_date} to {end_date}.
      We appreciate your timely payment.

      Best regards,
      IAFC GYM

     [Contact for any queries : 9876543210]
        """
        msg=gmail.Message(to=email,subject=sub,text=utext)
        con.send(msg)
        print("mail sentsuccessfully")


        messagebox.showinfo("Success","Fee submitted successfully")
        fee_name_entry.delete(0,'end')
        fee_phone_entry.delete(0,'end')
        amount_entry.delete(0,'end')
        fee_start_entry.delete(0,'end')
        fee_end_entry.delete(0,'end')
        submis_entry.delete(0,'end')
        

def view_member_click():
    main_frame.place_forget()
    view_member.place(relx=0, rely=0, relwidth=1, relheight=1)

def back_to_main2():
    view_member.place_forget()
    main_frame.place(relx=0, rely=0, relwidth=1, relheight=1)


def fee_submission_click():
    main_frame.place_forget()
    fee_submission.place(relx=0, rely=0, relwidth=1, relheight=1)


def back_to_main3():
    fee_submission.place_forget()
    main_frame.place(relx=0, rely=0, relwidth=1, relheight=1)       

def paid_mem():
    for widget in mini_frame.winfo_children():
        widget.destroy()

    # Create and place Treeview
    tree = ttk.Treeview(mini_frame, columns=("A", "B", "C", "D"), show="headings")

    # Set headings
    tree.heading("A", text="NAME")
    tree.heading("B", text="PHONE")
    tree.heading("C", text="AMOUNT")
    tree.heading("D", text="END DATE")

    # Set column widths and alignment
    tree.column("A", width=150, anchor="center")
    tree.column("B", width=200, anchor="center")
    tree.column("C", width=150, anchor="center")
    tree.column("D", width=100, anchor="center")

    # Add vertical scrollbar
    scrollbar = Scrollbar(mini_frame, orient=VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)

    # Pack Treeview and Scrollbar
    tree.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.pack(side=RIGHT, fill=Y)

    # Fetch data from the database and insert into the Treeview
    con = sqlite3.connect('gym.sqlite')
    cur = con.cursor()
    cur.execute("""SELECT name, phone, amount, end_date FROM fee_records WHERE
    (phone,end_date) IN (SELECT  phone, max(end_date) FROM fee_records group by phone
     having max(end_date) >= date('now'))""")

    for tup in cur.fetchall():
        tree.insert("", 'end', values=tup)
    
    con.close()


def all_mem():
    for widget in mini_frame.winfo_children():
        widget.destroy()

    # Create and place Treeview
    tree = ttk.Treeview(mini_frame, columns=("A", "B", "C", "D", "E"), show="headings")

    # Set headings
    tree.heading("A", text="ID")
    tree.heading("B", text="NAME")
    tree.heading("C", text="EMAIL")
    tree.heading("D", text="PHONE")
    tree.heading("E", text="JOIN DATE")

    # Set column widths and alignment
    tree.column("A", width=150, anchor="center")
    tree.column("B", width=150, anchor="center")
    tree.column("C", width=200, anchor="center")
    tree.column("D", width=150, anchor="center")
    tree.column("E", width=100, anchor="center")

    # Add vertical scrollbar
    scrollbar = Scrollbar(mini_frame, orient=VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)

    # Pack Treeview and Scrollbar
    tree.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.pack(side=RIGHT, fill=Y)

    # Fetch data from the database and insert into the Treeview
    con = sqlite3.connect('gym.sqlite')
    cur = con.cursor()
    cur.execute("SELECT id,name, email, phone, join_date FROM members")
    for tup in cur.fetchall():
        tree.insert("", 'end', values=tup)
    con.close()

def unpaid_mem(): 
    for widget in mini_frame.winfo_children():
        widget.destroy()

    # Create and place Treeview
    tree = ttk.Treeview(mini_frame, columns=("A", "B", "C", "D"), show="headings")

    # Set headings
    tree.heading("A", text="NAME")
    tree.heading("B", text="PHONE")
    tree.heading("C", text="AMOUNT")
    tree.heading("D", text="END DATE")

    # Set column widths and alignment
    tree.column("A", width=150, anchor="center")
    tree.column("B", width=200, anchor="center")
    tree.column("C", width=150, anchor="center")
    tree.column("D", width=100, anchor="center")
 

    # Add vertical scrollbar
    scrollbar = Scrollbar(mini_frame, orient=VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)

    # Pack Treeview and Scrollbar
    tree.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.pack(side=RIGHT, fill=Y)

    # Fetch data from the database and insert into the Treeview
    con = sqlite3.connect('gym.sqlite')
    cur = con.cursor()
    cur.execute("""
    SELECT name, phone, amount, end_date
    FROM fee_records
    WHERE (phone, end_date) IN (
        SELECT phone, MAX(end_date)
        FROM fee_records 
        GROUP BY phone
        HAVING MAX(end_date) < date('now')
    )
 """)

    rows = cur.fetchall()
    if not rows:
            messagebox.showinfo("No Unpaid Members", "All members have paid their fees.")
    else:
     for tup in rows:
         tree.insert("", 'end', values=tup)
    con.close()
    mail_bt()


def mail_bt():
    global s_mail
    s_mail=Button(view_member,text="SEND EMAIL",font=("Arial",20,"bold"),bd=5,width=15,command=send_remind)
    s_mail.place(relx=0.65,rely=0.75)

def hide_remind():
    global s_mail
    s_mail.place_forget()

def send_remind():
      # Fetch data from the database and insert into the Treeview
    con = sqlite3.connect('gym.sqlite')
    cur = con.cursor()
    cur.execute("""
    SELECT members.name, members.phone, email, end_date
    FROM fee_records join members on fee_records.phone = members.phone
    WHERE (members.phone, end_date) IN (
        SELECT members.phone, MAX(end_date)
        FROM fee_records join members on fee_records.phone = members.phone
        GROUP BY members.phone
        HAVING MAX(end_date) < date('now')
    )
 """)

    rows = cur.fetchall()
    con.close()
    for name,phone,email,end_date in rows:
         # plz change the email and app password for your use
        email_id="kumarrohitkumar9271@gmail.com"
        app_pass="jejbvkfjvnjf"
        con=gmail.GMail(email_id,app_pass)
        sub="Fee Submission Reminder"
        utext =f"""Hello {name},
        This is a reminder for your gym fee payment.
        Phone: {phone}
        Due Date: {end_date}
        Please make the payment at your earliest convenience.
        """
        msg=gmail.Message(to=email,subject=sub,text=utext)
        con.send(msg)
    messagebox.showinfo("Success",f"Reminder sent successfully")
    print("mail sent successfully")
    hide_remind()
    

root=Tk()
root.title("GYM")
root.geometry("800x800")
root.configure(bg="lightblue")

#main_frame 
main_frame = Frame(root, bg="navy blue")
main_frame.place(relx=0, rely=0, relwidth=1, relheight=1)

b1=Button(main_frame,text="ADD MEMBER",font=("Arial",20,"bold"),bd=5,width=20,command=add_member_click)
b2=Button(main_frame,text="VIEW MEMBERS",font=("Arial",20,"bold"),bd=5,width=20,command=view_member_click)
b3=Button(main_frame,text="FEE SUBMISSION",font=("Arial",20,"bold"),bd=5,width=20,command=fee_submission_click)
dt_lbl=Label(main_frame, text="", font=("Arial", 14, "bold"), bg="navy blue", fg="white")
dt_lbl.place(relx=0.87, rely=0.01)
show_dt()
footer_lbl= Label(main_frame, text="Developed by\n ROHIT KUMAR : kumarrohitkumar9271@gmail.com", font=("Arial", 12, "italic"), bg="navy blue", fg="white")
footer_lbl.pack(side="bottom") 

b1.place(relx=0.38,rely=0.2)
b2.place(relx=0.38,rely=0.4)
b3.place(relx=0.38,rely=0.6)


#ADD_member_frame
add_member_frame = Frame(root,bg="red")

b1=Button(add_member_frame,text="SAVE",font=("Arial",20,"bold"),bd=5,width=10,command=save_click)
b2=Button(add_member_frame,text="BACK",font=("Arial",20,"bold"),bd=5,width=10,command=back_to_main)

name_lbl=Label(add_member_frame,text="NAME",font=("Arial",20,"bold"),bd=5 ,width=30, bg ="red")
name_lbl.place(relx=0.19, rely=0.2)
add_name_entry=Entry(add_member_frame,font=("Arial",20,"bold"),bd=5,width=20)
add_name_entry.place(relx=0.4, rely=0.2)

calendar_btn2 = Button(add_member_frame, text="📅", font=("Arial", 16), command=lambda: show_calendar(add_join_date_entry))
calendar_btn2.place(relx=0.63,rely=0.6)


lbl1=Label(add_member_frame,text="EMAIL",font=("Arial",20,"bold"),bd=5 ,width=10, bg ="red")
add_email_entry=Entry(add_member_frame,font=("Arial",20,"bold"),bd=5,width=20)

lbl2=Label(add_member_frame,text="PHONE",font=("Arial",20,"bold"),bd=5 ,width=10, bg ="red")
add_phone_entry=Entry(add_member_frame,font=("Arial",20,"bold"),bd=5,width=20)

lbl3=Label(add_member_frame,text="AGE",font=("Arial",20,"bold"),bd=5 ,width=10, bg ="red")
add_age_entry=Entry(add_member_frame,font=("Arial",20,"bold"),bd=5,width=20)

lbl4=Label(add_member_frame,text="ADD MEMBER",font=("Arial",20,"bold"),bd=5 ,width=30, bg ="red")
lbl5=Label(add_member_frame,text="JOIN DATE",font=("Arial",20,"bold"),bd=5 ,width=10, bg ="red")
add_join_date_entry=Entry(add_member_frame,font=("Arial",20,"bold"),bd=5,width=20)
dt1_lbl=Label(add_member_frame, text="", font=("Arial", 14, "bold"), bg="red", fg="white")
dt1_lbl.place(relx=0.87, rely=0.01)
show_dt1()


b1.place(relx=0.45,rely=0.75)
b2.place(relx=0.45,rely=0.85)
lbl1.place(relx=0.3,rely=0.3)
add_email_entry.place(relx=0.4,rely=0.3)
lbl2.place(relx=0.3,rely=0.4)
add_phone_entry.place(relx=0.4,rely=0.4)
lbl3.place(relx=0.3,rely=0.5)
add_age_entry.place(relx=0.4,rely=0.5)
lbl4.place(relx=0.33, rely= 0.1)
lbl5.place(relx=0.28,rely=0.6)
add_join_date_entry.place(relx=0.4,rely=0.6)


# view_member_frame
view_member = Frame(root,bg="green")


b1=Button(view_member,text="ALL MEMBER", font=('arial',20,'bold'),width=15,bd=5, command=all_mem)
b1.place(relx=0.01,rely=0.01)
b3=Button(view_member,text="PAID MEM.", font=('arial',20,'bold'),width=15,bd=5, command=paid_mem)
b3.place(relx=0.01,rely=0.1)

b4=Button(view_member,text="UNPAID MEM.", font=('arial',20,'bold'),width=15,bd=5,command=unpaid_mem)
b4.place(relx=0.01,rely=0.19)

#s_mail=Button(view_member,text="SEND EMAIL",font=("Arial",20,"bold"),bd=5,width=15,command=send_remind)
#s_mail.place(relx=0.65,rely=0.75)

b2=Button(view_member,text="BACK",font=("Arial",20,"bold"),bd=5,width=10,command=back_to_main2)
b2.place(relx=0.45,rely=0.85)

srch_mem=Button(view_member,text="SEARCH MEM.",font=("Arial",20,"bold"),bd=5,width=15, command=srch_mem)
srch_mem.place(relx=0.01,rely=0.28)


dt2_lbl=Label(view_member, text="", font=("Arial", 14, "bold"), bg="green", fg="white")
dt2_lbl.place(relx=0.87, rely=0.01)
show_dt2()

# Create a mini frame for the table
mini_frame = Frame(view_member, bg="white", bd=3, relief="ridge")
mini_frame.place(relx=0.3, rely=0.2, width=800, height=400)




# fee_submission 

fee_submission= Frame (root,bg="green")

fee_lbl=Label(fee_submission, text="FEE SUBMISSION", font=("Arial", 40, "bold"), bg="green", fg="black")
fee_lbl.place(relx=0.35, rely=0.05)

dt3_lbl=Label(fee_submission, text="", font=("Arial", 14, "bold"), bg="green", fg="white")
dt3_lbl.place(relx=0.87, rely=0.01)
show_dt3()


b1=Button(fee_submission ,text="BACK",font=("Arial",20,"bold"),bd=5,width=10,command=back_to_main3)
b1.place(relx=0.45,rely=0.85)
b2=Button(fee_submission ,text="SUBMIT",font=("Arial",20,"bold"),bd=5,width=10,command=save_fee)
b2.place(relx=0.45,rely=0.75)

lbl1=Label(fee_submission,text="NAME",font=("Arial",20,"bold"),bd=5 ,width=10, bg ="green")
fee_name_entry=Entry(fee_submission,font=("Arial",20,"bold"),bd=5,width=20)

lbl2=Label(fee_submission,text="PHONE",font=("Arial",20,"bold"),bd=5 ,width=10, bg ="green")
fee_phone_entry=Entry(fee_submission,font=("Arial",20,"bold"),bd=5,width=20)

lbl3=Label(fee_submission,text="AMOUNT",font=("Arial",20,"bold"),bd=5 ,width=10, bg ="green")
amount_entry=Entry(fee_submission,font=("Arial",20,"bold"),bd=5,width=20)

lbl4=Label(fee_submission,text="START DATE",font=("Arial",20,"bold"),bd=5 ,width=10, bg ="green")
fee_start_entry=Entry(fee_submission,font=("Arial",20,"bold"),bd=5,width=20)
calendar_btn1 = Button(fee_submission, text="📅", font=("Arial", 16), command=lambda: show_calendar(fee_start_entry))
calendar_btn1.place(relx=0.45,rely=0.6)

lbl5=Label(fee_submission,text="END DATE",font=("Arial",20,"bold"),bd=5 ,width=10, bg ="green")
fee_end_entry=Entry(fee_submission,font=("Arial",20,"bold"),bd=5,width=20)
calendar_btn2 = Button(fee_submission, text="📅", font=("Arial", 16), command=lambda: show_calendar(fee_end_entry))
calendar_btn2.place(relx=0.86,rely=0.6)

lbl6=Label(fee_submission,text="SUBMISSION DATE",font=("Arial",20,"bold"),bd=5 ,width=30, bg ="green")
calendar_btn3=Button(fee_submission, text="📅", font=("Arial", 16), command=lambda: show_calendar(submis_entry))
calendar_btn3.place(relx=0.91,rely=0.28)

submis_entry=Entry(fee_submission,font=("Arial",20,"bold"),bd=5,width=20) 

lbl1.place(relx=0.3,rely=0.3)
fee_name_entry.place(relx=0.4,rely=0.3)
lbl2.place(relx=0.3,rely=0.4)
fee_phone_entry.place(relx=0.4,rely=0.4)
lbl3.place(relx=0.3,rely=0.5)
amount_entry.place(relx=0.4,rely=0.5)
lbl4.place(relx=0.12,rely=0.6)
fee_start_entry.place(relx=0.24,rely=0.6)
lbl5.place(relx=0.53,rely=0.6)
fee_end_entry.place(relx=0.65,rely=0.6)
lbl6.place(relx=0.65,rely=0.2)
submis_entry.place(relx=0.7,rely=0.28)
root.mainloop()
