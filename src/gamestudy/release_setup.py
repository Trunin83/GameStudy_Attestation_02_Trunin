"""Explicit first-run budget setup. Existing history is never reset."""
from contextlib import closing
from pathlib import Path
import math,sqlite3

def budget_path(root):
    return Path(root)/'research_agent/budget/research_budget.sqlite'

def budget_settings(root):
    db=budget_path(root)
    if not db.is_file(): return None
    # A URI in read-only mode prevents accidental DB creation.
    with closing(sqlite3.connect(db.resolve().as_uri()+'?mode=ro',uri=True)) as con:
        row=con.execute('SELECT historical,cap FROM settings WHERE id=1').fetchone()
    if row is None: raise ValueError('Budget settings missing; existing DB was not modified')
    return {'historical_rub':float(row[0]),'project_limit':float(row[1])}

def initialize_budget(root,cap):
    cap=float(cap)
    if not math.isfinite(cap) or cap<=0: raise ValueError('A positive finite budget is required')
    db=budget_path(root)
    if db.exists(): return budget_settings(root)
    from .assessment_pipeline import BudgetLedger
    db.parent.mkdir(parents=True,exist_ok=True)
    BudgetLedger(db,historical_rub=0.,project_limit=cap)
    return budget_settings(root)
