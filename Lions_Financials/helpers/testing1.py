import sqlite3
import pandas as pd
import csv

conn = sqlite3.connect("database.db")
cur = conn.cursor()

item = cur.execute("select * from table2 where id = 16;").fetchall()
print(item)

