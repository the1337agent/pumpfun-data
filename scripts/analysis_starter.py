#!/usr/bin/env python3
"""Starter aggregates on sample slice. pip install duckdb"""
import duckdb
con=duckdb.connect()
print(con.execute("SELECT mayhem_mode,count(*) n,avg(bundle_size) avg_bundle FROM 'data/samples/launches_sample_2k.csv' GROUP BY 1").fetchall())
print("Gate: ex-top3>1.03, n>=200, both halves, +1s exit, 2x costs. Modelled fills != live edge.")
