import sqlite3

# Connect to SQLite database file (creates file if it doesn't exist)
conn = sqlite3.connect("signup_hw.db.py")
cursor = conn.cursor()

# Drop table so script can be re-run cleanly in class
cursor.execute("DROP TABLE IF EXISTS users")

# STUDENT CODE GOES IN THIS SECTION ONLY!!!
#--------------------------------------------------------------------------------------
# STEP 1: Create users table
# TO DO: Create a table called users with fields
# user_id, first_name, last_name, email, username, password_hash, signup_date, country, age
# I have started the table for you with the primary key 'user_id'
cursor.execute("""
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NULL,
    email TEXT NOT NULL UNIQUE,
    username TEXT NOT NULL,
    password_hash TEXT NOT NULL,
    signup_date TEXT NOT NULL,
    country TEXT NOT NULL,
    age INTEGER NOT NULL
)""")

# STEP 2: Insert sample fake users
# TO DO: Create a list called users that will store all 10 of your fake users information.
# I have started it for you

users = [("Naruto", "Uzumaki", "ramen@example.com", "LoveRamen1", "hash_naruto1", "2026-06-01", "JAPAN", 16),
("Sasuke", "Uchiha", "chidori@example.com", "UchihaSasuke", "hash_sasuke2", "2025-01-02", "USA", 16),
("Sakura", "Haruno", "sakura@example.com", "CherryBlossom", "hash_sakura3", "2025-02-14", "JAPAN", 17),
("Kakashi", "Hatake", "kakashi@example.com", "CopyNinja", "hash_kakashi4", "2025-03-10", "JAPAN", 29),
("Hinata", "Hyuga", "hinata@example.com", "ByakuganPrincess", "hash_hinata5", "2025-04-05", "USA", 16),
("Shikamaru", "Nara", "shikamaru@example.com", "ShadowMaster", "hash_shika6", "2025-05-19", "CANADA", 17),
("Gaara", "Sabaku", "gaara@example.com", "SandKazekage", "hash_gaara7", "2025-06-22", "USA", 18),
("Itachi", "Uchiha", "itachi@example.com", "AnbuCaptain", "hash_itachi8", "2025-07-30", "UK", 21),
("Tsunade", "Senju", "tsunade@example.com", "FifthHokage", "hash_tsunade9", "2025-08-12", "JAPAN", 50),
("Jiraiya", "Ogata", "jiraiya@example.com", "ToadSage", "hash_jiraiya10", "2025-09-25", "USA", 50)]


#------------------------------------------------------------------------------------
# DO NOT CODE PASS HERE!!!
# STEP 3: Run the python script! Once your done creating your table and adding in the user information
# You should run the program and it will create your database called signup_hw.db.
# You can then view it in your terminal and you can upload the .db file to a database viewer thats provided on Canvas.

cursor.executemany("""
INSERT INTO users (
    first_name, last_name, email, username, password_hash,
    signup_date, country, age
) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
""", users)

conn.commit()
conn.close()

print("✅ signup_hw.db created with users table and sample data.")

print()

conn = sqlite3.connect("signup_hw.db.PY")
cur = conn.cursor()
for row in cur.execute("SELECT * FROM users LIMIT 10"):
    print(row)
conn.close()