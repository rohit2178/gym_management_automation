import sqlite3

def genrate():

 con = sqlite3.connect('gym.sqlite')
 cur = con.cursor()

 # Drop the old table

 # Create fresh table with UNIQUE email
 cur.execute('''
    CREATE TABLE IF NOT EXISTS members (id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        phone TEXT UNIQUE NOT NULL,
        age TEXT NOT NULL,
        join_date TEXT NOT NULL,UNIQUE(name,phone,email)
    )
 ''')

 con.commit()
 con.close()



def genrate2():
    conobj = sqlite3.connect('gym.sqlite')
    cursor = conobj.cursor()
    
  

    query='''CREATE TABLE IF NOT EXISTS fee_records (
                        name TEXT NOT NULL,
                        phone TEXT NOT NULL,
                        amount TEXT NOT NULL,
                        start_date TEXT NOT NULL,
                        end_date TEXT NOT NULL,
                        submission_date TEXT NOT NULL,
                        foreign key(phone) references members(phone)
                    )'''



    cursor.execute(query)
    conobj.commit()
    conobj.close()

