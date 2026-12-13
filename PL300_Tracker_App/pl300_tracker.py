#!/usr/bin/env python3
"""PL-300 Study Tracker - desktop app (Tkinter). Run: python pl300_tracker.py"""
import json, webbrowser, tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path

DAYS = json.loads(r'''[{"n": 1, "date": "Fri Dec 11", "focus": "Foundations + diagnostic", "read": "At a Glance, Section 1, Ch.1", "links": [["Study guide", "https://learn.microsoft.com/credentials/certifications/resources/study-guides/pl-300"], ["Connect to data", "https://learn.microsoft.com/power-bi/connect-data/desktop-connect-to-data"]], "todo": ["Install Power BI Desktop", "Copy the Lab 0 CSVs from /Data into a working folder", "Take the official practice assessment cold", "Log score per domain in Scorecard.md", "Memorize Import / DirectQuery / Live / Dual / Direct Lake"]}, {"n": 2, "date": "Sat Dec 12", "focus": "Power Query", "read": "Ch.2.1-2.4", "links": [["Power Query docs", "https://learn.microsoft.com/power-query/"], ["Data profiling", "https://learn.microsoft.com/power-query/data-profiling-tools"]], "todo": ["Lab 1 steps 1-3", "Profile the entire dataset", "Practice Remove Duplicates, Replace Errors, Fill Down, Using Locale", "Flashcards 18-20"]}, {"n": 3, "date": "Sun Dec 13", "focus": "Combine and reshape", "read": "Ch.2.5, Section 2.3, V1-V2", "links": [["Merge", "https://learn.microsoft.com/power-query/merge-queries-overview"], ["Append", "https://learn.microsoft.com/power-query/append-queries"], ["Unpivot", "https://learn.microsoft.com/power-query/unpivot-column"]], "todo": ["Finish Lab 1", "Sketch the six join kinds from memory", "Unpivot Other Columns test (add an Apr column)", "Folder connector: Combine & Transform", "Bank B1-B5"]}, {"n": 4, "date": "Mon Dec 14", "focus": "Query folding, dataflows", "read": "Ch.2.6-2.10", "links": [["Query folding", "https://learn.microsoft.com/power-query/query-folding-basics"], ["Dataflows", "https://learn.microsoft.com/power-query/dataflows/overview-dataflows-across-power-platform-dynamics-365"]], "todo": ["List folding breakers from memory", "Reference vs Duplicate: do both and compare", "Section 4 Q1-Q2", "Flashcards 19-20"]}, {"n": 5, "date": "Tue Dec 15", "focus": "Star schema, relationships", "read": "Ch.3.1-3.4", "links": [["Star schema", "https://learn.microsoft.com/power-bi/guidance/star-schema"], ["Relationships", "https://learn.microsoft.com/power-bi/transform-model/desktop-create-and-manage-relationships"]], "todo": ["Lab 2 steps 1-4", "Turn a flat table into a star (Case Study 1.1)", "Explain why bi-directional is a last resort", "Flashcards 21, 25"]}, {"n": 6, "date": "Wed Dec 16", "focus": "Dates, measures, optimization", "read": "Ch.3.5-3.9, Ch.18.5-18.7", "links": [["Date tables", "https://learn.microsoft.com/power-bi/transform-model/desktop-date-tables"], ["Data reduction", "https://learn.microsoft.com/power-bi/guidance/import-modeling-data-reduction"]], "todo": ["Finish Lab 2", "Build a hierarchy and a Sort by column", "Turn off Auto date/time", "Bank B6-B13, Section 4 Q3-Q4"]}, {"n": 7, "date": "Thu Dec 17", "focus": "DAX core, part 1", "read": "Section 2.1, Ch.4.1-4.4", "links": [["CALCULATE", "https://dax.guide/calculate/"], ["DAX overview", "https://learn.microsoft.com/dax/dax-overview"], ["SQLBI guides", "https://www.sqlbi.com/guides/dax/"]], "todo": ["Lab 3 first half (CALCULATE, % of total, % of category)", "Explain filter vs row context vs context transition aloud", "Quick pass on flashcards 1-25"]}, {"n": 8, "date": "Fri Dec 18", "focus": "Time intelligence, ALL variants", "read": "Ch.4.5-4.11, V6", "links": [["Time intelligence", "https://learn.microsoft.com/dax/time-intelligence-functions-dax"], ["RANKX", "https://dax.guide/rankx/"], ["KEEPFILTERS", "https://dax.guide/keepfilters/"]], "todo": ["Finish Lab 3 (YTD, PY, YoY %, RANKX, USERELATIONSHIP)", "Reproduce the RANKX all-1s bug and fix it", "Section 4 Q5-Q6, Mock M17-M25"]}, {"n": 9, "date": "Sat Dec 19", "focus": "Advanced DAX, visual calcs, calc groups", "read": "Ch.9, Section 2.2", "links": [["Visual calculations", "https://learn.microsoft.com/power-bi/transform-model/desktop-visual-calculations-overview"], ["Calculation groups", "https://learn.microsoft.com/power-bi/transform-model/calculation-groups"]], "todo": ["Lab 6 steps 1-2", "Write 10 measures from memory using VAR/RETURN", "Section 4 Q15, Bank B29", "Flashcards 11-14"]}, {"n": 10, "date": "Sun Dec 20", "focus": "Visuals, interactivity", "read": "Ch.5.1-5.5, Ch.12", "links": [["Drillthrough", "https://learn.microsoft.com/power-bi/create-reports/desktop-drillthrough"], ["Bookmarks", "https://learn.microsoft.com/power-bi/create-reports/desktop-bookmarks"]], "todo": ["Lab 4 pages 1-2 (conditional formatting, Edit interactions, Sync slicers, drillthrough, tooltip)", "Explain drill down vs drillthrough", "Section 4 Q7-Q8"]}, {"n": 11, "date": "Mon Dec 21", "focus": "AI visuals, accessibility, paginated", "read": "Ch.5.6-5.10, Ch.13", "links": [["Key influencers", "https://learn.microsoft.com/power-bi/visuals/power-bi-visualization-influencers"], ["Decomposition tree", "https://learn.microsoft.com/power-bi/visuals/power-bi-visualization-decomposition-tree"], ["Accessibility", "https://learn.microsoft.com/power-bi/create-reports/desktop-accessibility-creating-reports"], ["Report Builder", "https://learn.microsoft.com/power-bi/paginated-reports/report-builder-power-bi"]], "todo": ["Lab 4 page 3 (field parameter, bookmarks, mobile layout, alt text)", "Memorize: alerts only on card/KPI/gauge tiles", "Mock M26-M38, Bank B14-B21"]}, {"n": 12, "date": "Tue Dec 22", "focus": "Workspaces, gateways, refresh", "read": "Ch.6.1-6.5, Ch.14.1-14.2", "links": [["Workspace roles", "https://learn.microsoft.com/fabric/fundamentals/roles-workspaces"], ["Gateway", "https://learn.microsoft.com/power-bi/connect-data/service-gateway-onprem"], ["Incremental refresh", "https://learn.microsoft.com/power-bi/connect-data/incremental-refresh-overview"], ["Scheduled refresh", "https://learn.microsoft.com/power-bi/connect-data/refresh-scheduled-refresh"]], "todo": ["Lab 5 steps 1, 5-8", "Memorize the role table (Admin / Member / Contributor / Viewer)", "Section 4 Q10, Q12, Bank B22-B27"]}, {"n": 13, "date": "Wed Dec 23", "focus": "RLS, OLS, governance", "read": "Ch.6.6-6.12, V5, V8", "links": [["RLS", "https://learn.microsoft.com/fabric/security/service-admin-row-level-security"], ["OLS", "https://learn.microsoft.com/fabric/security/service-admin-object-level-security"], ["Pipelines", "https://learn.microsoft.com/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines"], ["Endorsement", "https://learn.microsoft.com/power-bi/collaborate-share/service-endorse-content"]], "todo": ["Lab 5 steps 2-4, 9-11 (static + dynamic RLS, View as)", "Prove RLS does not apply to Admins", "Section 4 Q9, Q11, Mock M40-M47"]}, {"n": 14, "date": "Thu Dec 24", "focus": "2026 features + checkpoint", "read": "Section 3, Section 4 Q13-Q14", "links": [["Copilot", "https://learn.microsoft.com/power-bi/create-reports/copilot-introduction"], ["Direct Lake", "https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview"], ["Performance Analyzer", "https://learn.microsoft.com/power-bi/create-reports/desktop-performance-analyzer"], ["DAX query view", "https://learn.microsoft.com/power-bi/transform-model/dax-query-view"]], "todo": ["Lab 6 step 3 (Performance Analyzer to DAX Query View); steps 4-5 only with a Fabric trial", "Memorize the 3 Direct Lake fallback triggers", "Mock M39, M48-M50", "Section 4 Q1-Q15 cold (target 13+)"]}, {"n": 15, "date": "Fri Dec 25", "focus": "Case Study 1 (light day)", "read": "Section 5, Case 1", "links": [["Study guide", "https://learn.microsoft.com/credentials/certifications/resources/study-guides/pl-300"]], "todo": ["Case Study 1 timed (20 min) and score it", "Review each miss: constraint, right answer, trap", "Flashcards 1-12"]}, {"n": 16, "date": "Sat Dec 26", "focus": "Case Study 2 + repair", "read": "Section 5, Case 2", "links": [], "todo": ["Case Study 2 timed (20 min)", "Link each symptom to a tool (slow DAX, slow display, stale data)", "Redo your weakest lab"]}, {"n": 17, "date": "Sun Dec 27", "focus": "Full mock exam", "read": "Ch.16", "links": [], "todo": ["All 50 questions in one 100-minute sitting, no notes", "Score by domain in Scorecard.md", "1 hour reviewing mistakes (Mistake_Log.md)"]}, {"n": 18, "date": "Mon Dec 28", "focus": "Weak-domain deep dive", "read": "Chapter of your weakest domain", "links": [["Free Learn course", "https://learn.microsoft.com/training/courses/pl-300t00"]], "todo": ["Re-read the chapter and redo its lab", "Redo every missed mock question cold", "Bank B misses"]}, {"n": 19, "date": "Tue Dec 29", "focus": "Second practice assessment", "read": "Section 1 traps", "links": [["Practice assessment", "https://learn.microsoft.com/credentials/certifications/power-bi-data-analyst/practice/assessment?assessment-type=practice&assessmentId=18"]], "todo": ["Retake the official assessment and compare with Day 1", "Log remaining misses", "Flashcards 1-25"]}, {"n": 20, "date": "Wed Dec 30", "focus": "Final review", "read": "Ch.8.1, 8.3, V9, Ch.17", "links": [["Study guide (check for skill changes)", "https://learn.microsoft.com/credentials/certifications/resources/study-guides/pl-300"]], "todo": ["Redraw from memory: star schema, CALCULATE steps, RLS flow, incremental refresh", "Recite: 1 GB, 8/48 refreshes, 1M rows, top 1,000 profiling", "Redo the Lab 3 DAX workout from memory"]}, {"n": 21, "date": "Thu Dec 31", "focus": "Rest", "read": "Memory sheet only", "links": [["Exam page", "https://learn.microsoft.com/credentials/certifications/data-analyst-associate/"]], "todo": ["30-45 min of flashcards and the trap list, then stop", "Confirm booking, ID and testing setup", "Sleep early"]}]''')
SAVE = Path.home() / ".pl300_tracker.json"
RESOURCES = [
 ("Official study guide","https://learn.microsoft.com/credentials/certifications/resources/study-guides/pl-300"),
 ("Exam page","https://learn.microsoft.com/credentials/certifications/data-analyst-associate/"),
 ("Free Learn course","https://learn.microsoft.com/training/courses/pl-300t00"),
 ("Official practice assessment","https://learn.microsoft.com/credentials/certifications/power-bi-data-analyst/practice/assessment?assessment-type=practice&assessmentId=18"),
 ("DAX Guide","https://dax.guide"),("SQLBI","https://www.sqlbi.com"),
 ("Guy in a Cube","https://www.youtube.com/@GuyInACube"),
 ("Power BI Desktop download","https://powerbi.microsoft.com/desktop"),
]
SCORE_ROWS = ["Day 1 practice assessment","Day 14 Section 4 quiz (/15)","Day 17 full mock (/50)","Day 19 practice assessment"]
SCORE_COLS = ["Prepare","Model","Visualize","Manage","Total"]

def load():
    try: return json.loads(SAVE.read_text(encoding="utf-8"))
    except Exception: return {}
def save(d):
    try: SAVE.write_text(json.dumps(d, indent=1), encoding="utf-8")
    except Exception as e: messagebox.showerror("Save failed", str(e))

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("PL-300 Study Tracker"); self.geometry("1000x680"); self.minsize(820,540)
        self.data = load()
        self.data.setdefault("checks", {}); self.data.setdefault("notes", {})
        self.data.setdefault("scores", {}); self.data.setdefault("mistakes", [])
        self.cur = 0
        top = ttk.Frame(self); top.pack(fill="x", padx=10, pady=(10,4))
        ttk.Label(top, text="PL-300: 3-week plan (Dec 11 - Dec 31, 2026)", font=("Segoe UI",13,"bold")).pack(side="left")
        self.overall = ttk.Label(top, text=""); self.overall.pack(side="right")
        self.bar = ttk.Progressbar(self, maximum=100); self.bar.pack(fill="x", padx=10, pady=(0,6))
        nb = ttk.Notebook(self); nb.pack(fill="both", expand=True, padx=10, pady=(0,10))
        self.t_days, self.t_score, self.t_mist, self.t_res = (ttk.Frame(nb) for _ in range(4))
        for f,t in ((self.t_days,"Daily plan"),(self.t_score,"Scorecard"),(self.t_mist,"Mistake log"),(self.t_res,"Resources")):
            nb.add(f, text=t)
        self.build_days(); self.build_score(); self.build_mist(); self.build_res()
        self.select(self.first_open())
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    # ---- Daily plan
    def build_days(self):
        left = ttk.Frame(self.t_days); left.pack(side="left", fill="y", padx=(6,4), pady=6)
        self.lb = tk.Listbox(left, width=34, activestyle="none", exportselection=False)
        self.lb.pack(fill="y", expand=True)
        self.lb.bind("<<ListboxSelect>>", lambda e: self.lb.curselection() and self.select(self.lb.curselection()[0]))
        right = ttk.Frame(self.t_days); right.pack(side="left", fill="both", expand=True, padx=6, pady=6)
        self.h1 = ttk.Label(right, font=("Segoe UI",14,"bold")); self.h1.pack(anchor="w")
        self.h2 = ttk.Label(right, font=("Segoe UI",10,"italic")); self.h2.pack(anchor="w", pady=(0,6))
        self.rd = ttk.Label(right, wraplength=640, justify="left"); self.rd.pack(anchor="w")
        ttk.Label(right, text="Links", font=("Segoe UI",10,"bold")).pack(anchor="w", pady=(8,0))
        self.linkbox = ttk.Frame(right); self.linkbox.pack(anchor="w", fill="x")
        ttk.Label(right, text="To do", font=("Segoe UI",10,"bold")).pack(anchor="w", pady=(8,0))
        self.todobox = ttk.Frame(right); self.todobox.pack(anchor="w", fill="x")
        ttk.Label(right, text="Notes / what I got wrong", font=("Segoe UI",10,"bold")).pack(anchor="w", pady=(8,0))
        self.note = tk.Text(right, height=8, wrap="word"); self.note.pack(fill="both", expand=True)
        self.note.bind("<KeyRelease>", self.save_note)
        nav = ttk.Frame(right); nav.pack(fill="x", pady=(6,0))
        ttk.Button(nav, text="< Prev", command=lambda: self.select(max(0,self.cur-1))).pack(side="left")
        ttk.Button(nav, text="Next >", command=lambda: self.select(min(len(DAYS)-1,self.cur+1))).pack(side="left", padx=4)
        ttk.Button(nav, text="Mark day done", command=self.mark_all).pack(side="right")
        ttk.Button(nav, text="Reset day", command=self.reset_day).pack(side="right", padx=4)

    def key(self, i, j): return f"{DAYS[i]['n']}-{j}"
    def day_done(self, i): 
        t = DAYS[i]["todo"]; return sum(bool(self.data["checks"].get(self.key(i,j))) for j in range(len(t))), len(t)
    def first_open(self):
        for i in range(len(DAYS)):
            a,b = self.day_done(i)
            if a<b: return i
        return len(DAYS)-1
    def refresh_list(self):
        self.lb.delete(0,"end")
        for i,d in enumerate(DAYS):
            a,b = self.day_done(i)
            mark = "[x]" if a==b else f"[{a}/{b}]"
            self.lb.insert("end", f"{mark} Day {d['n']:>2}  {d['date'][4:]}  {d['focus'][:22]}")
        self.lb.selection_clear(0,"end"); self.lb.selection_set(self.cur); self.lb.see(self.cur)
        tot = sum(len(d["todo"]) for d in DAYS)
        done = sum(self.day_done(i)[0] for i in range(len(DAYS)))
        self.bar["value"] = 100*done/tot
        self.overall.config(text=f"{done}/{tot} tasks ({100*done//tot}%)")
    def select(self, i):
        self.cur = i; d = DAYS[i]
        self.h1.config(text=f"Day {d['n']} - {d['date']}"); self.h2.config(text=d["focus"])
        self.rd.config(text=f"Read in your kit: {d['read']}   |   ~3h: 1h reading, 1.5h building in Power BI Desktop, 30 min questions")
        for w in self.linkbox.winfo_children(): w.destroy()
        if not d["links"]: ttk.Label(self.linkbox, text="none needed").pack(anchor="w")
        for name,url in d["links"]:
            l = tk.Label(self.linkbox, text=name, fg="#0b57d0", cursor="hand2", font=("Segoe UI",10,"underline"))
            l.pack(anchor="w"); l.bind("<Button-1>", lambda e,u=url: webbrowser.open(u))
        for w in self.todobox.winfo_children(): w.destroy()
        self.vars = []
        for j,t in enumerate(d["todo"]):
            v = tk.BooleanVar(value=bool(self.data["checks"].get(self.key(i,j))))
            self.vars.append(v)
            ttk.Checkbutton(self.todobox, text=t, variable=v, command=lambda j=j: self.toggle(j)).pack(anchor="w")
        self.note.delete("1.0","end"); self.note.insert("1.0", self.data["notes"].get(str(d["n"]),""))
        self.refresh_list()
    def toggle(self, j):
        self.data["checks"][self.key(self.cur,j)] = self.vars[j].get(); save(self.data); self.refresh_list()
    def mark_all(self):
        for j,v in enumerate(self.vars): v.set(True); self.data["checks"][self.key(self.cur,j)] = True
        save(self.data); self.refresh_list()
    def reset_day(self):
        for j,v in enumerate(self.vars): v.set(False); self.data["checks"][self.key(self.cur,j)] = False
        save(self.data); self.refresh_list()
    def save_note(self, _=None):
        self.data["notes"][str(DAYS[self.cur]["n"])] = self.note.get("1.0","end-1c"); save(self.data)

    # ---- Scorecard
    def build_score(self):
        f = ttk.Frame(self.t_score); f.pack(anchor="nw", padx=12, pady=12)
        for c,h in enumerate(["Check"]+SCORE_COLS): ttk.Label(f, text=h, font=("Segoe UI",10,"bold")).grid(row=0,column=c,padx=4,pady=4,sticky="w")
        self.sv = {}
        for r,name in enumerate(SCORE_ROWS, start=1):
            ttk.Label(f, text=name).grid(row=r,column=0,sticky="w",padx=4,pady=3)
            for c,col in enumerate(SCORE_COLS, start=1):
                k=f"{name}|{col}"; v=tk.StringVar(value=self.data["scores"].get(k,""))
                v.trace_add("write", lambda *a,k=k,v=v: (self.data["scores"].__setitem__(k,v.get()), save(self.data)))
                ttk.Entry(f, textvariable=v, width=9).grid(row=r,column=c,padx=4,pady=3)
        ttk.Label(f, text="Targets: quiz 13+/15, full mock 35+/50 (45+ = exam-ready).").grid(row=len(SCORE_ROWS)+1,column=0,columnspan=6,sticky="w",pady=10)

    # ---- Mistake log
    def build_mist(self):
        cols=("date","question","constraint","trap")
        self.tree = ttk.Treeview(self.t_mist, columns=cols, show="headings", height=14)
        for c,w in zip(cols,(90,220,260,260)): self.tree.heading(c,text=c.capitalize()); self.tree.column(c,width=w)
        self.tree.pack(fill="both", expand=True, padx=8, pady=8)
        frm = ttk.Frame(self.t_mist); frm.pack(fill="x", padx=8, pady=(0,8))
        self.me = []
        for c in cols:
            e=ttk.Entry(frm); e.pack(side="left", fill="x", expand=True, padx=2); e.insert(0,c); self.me.append(e)
        ttk.Button(frm,text="Add",command=self.add_m).pack(side="left",padx=4)
        ttk.Button(frm,text="Delete selected",command=self.del_m).pack(side="left")
        self.fill_m()
    def fill_m(self):
        self.tree.delete(*self.tree.get_children())
        for m in self.data["mistakes"]: self.tree.insert("", "end", values=m)
    def add_m(self):
        self.data["mistakes"].append([e.get() for e in self.me]); save(self.data); self.fill_m()
    def del_m(self):
        s=self.tree.selection()
        if s: del self.data["mistakes"][self.tree.index(s[0])]; save(self.data); self.fill_m()

    # ---- Resources
    def build_res(self):
        for name,url in RESOURCES:
            l=tk.Label(self.t_res,text=name,fg="#0b57d0",cursor="hand2",font=("Segoe UI",11,"underline"))
            l.pack(anchor="w",padx=12,pady=4); l.bind("<Button-1>",lambda e,u=url: webbrowser.open(u))
        ttk.Label(self.t_res,text="Links were written from memory; if one breaks, search its title on Microsoft Learn.").pack(anchor="w",padx=12,pady=10)

    def on_close(self): save(self.data); self.destroy()

if __name__ == "__main__":
    App().mainloop()
