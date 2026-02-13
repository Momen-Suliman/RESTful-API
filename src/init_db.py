'''
CS 3700 - Networking & Distributed Computing - Fall 2025
Instructor: Thyago Mota
Student: Momen Suliman
Description: Project 02 - Incidents WS (db initialization)
Observation: RUN IT FROM THE MAIN PROJECT'S FOLDER
'''

import sqlite3
import csv
import os

try: 
    os.makedirs('instance')
except: 
    pass

conn = sqlite3.connect('instance/incidents.db')

with open('src/incidents.sql') as f:
    conn.executescript(f.read())

conn.commit()

# load incidents data
cur = conn.cursor()
count = 0
# TODO #1: populate the incidents table (defined in src/incidents.sql) from data/incidents.csv
#pull from csv and insert into defined sql db
with open('data/incidents.csv', encoding='latin-1') as f:
    reader = csv.reader(f)
    headers = next(reader)
    for row in reader:
        sql = 'INSERT INTO incidents (slug, event_date, year, month, actor, actor_type, organization, industry_code, industry, motive, event_type, event_subtype, description, source_url, country, actor_country) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)'
        cur.execute(sql, row[:16])
        count += 1
conn.commit()

sql = 'SELECT COUNT(*) FROM incidents'
cur.execute(sql)
row = cur.fetchone()
print(row[0], 'incidents inserted!')

conn.close()