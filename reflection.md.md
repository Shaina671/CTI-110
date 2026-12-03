# DHW2 – Query Analysis Questions

After you run `run_queries.py`, review your output and answer the questions below in complete sentences.

> **Important:** Your exact answers will be different from your classmates because each student may enter different fake user data.  
> Focus on explaining what your own query results show.

## 1) All Users (`SELECT * FROM users`)
How many total rows (users) are displayed in your output?  
Does this match the number of users you intended to insert?

# ANSWER: There are 10 total rows (users) displayed in my output. Yes, this matches the exact number of fake users I intended to insert into the database. 

## 2) Name + Email (`SELECT first_name, last_name, email FROM users`)
What information is shown in this query that is different from Query #1?  

# ANSWER: This query only displays three specific columns (first_name, last_name, and email) for each user instead of returning all nine columns from the table. Unlike Query #1, it hides details such as user_id, username, password_hash, signup_date, country, and age.

## 3) Users from USA (`WHERE country = 'USA'`)
How many users from the USA appear in your results?

# ANSWER: There are 4 users from the USA in my results: Sasuke Uchiha, Hinata Hyuga, Gaara Sabaku, and Jiraiya Ogata. 

## 4) Total User Count (`COUNT(*)`)
What value did your `total_users` query return?  
How can this query help you check whether your data was inserted correctly?

# ANSWER: My total_users query returned a value of 10. This query helps verify that the data was inserted correctly by confirming that the exact number of records stored in the users table matches the 10 entries in my Python list without any missing or duplicate rows.

## 5) 3 Most Recent Signups (`ORDER BY signup_date DESC LIMIT 3`)
Which 3 usernames appear as the most recent in **your** output?  

# ANSWER: The 3 usernames that appear as the most recent in my output are LoveRamen1 (2026-06-01), ToadSage (2025-09-25), and FifthHokage (2025-08-12). 

---

> What should be in your zipped folder when you turn it in to Canvas -> create_signup_db.py, run_queries.py, signup_he.db, and reflection.md