import tkinter as tk
from tkinter import simpledialog
from tkinter import messagebox

# ==========================
# Match Variables
# ==========================

total_runs = 0
wickets = 0
balls = 0

innings = 1

over_history = []

batting_scorecard = []

fall_of_wickets = []

undo_stack = []

partnership_runs = 0
partnership_balls = 0

wide_runs = 0
no_ball_runs = 0
bye_runs = 0
leg_bye_runs = 0

striker_runs = 0
striker_balls = 0
striker_fours = 0
striker_sixes = 0

non_runs = 0
non_balls = 0
non_fours = 0
non_sixes = 0

bowlers = {}

first_innings_summary = {}

team_name = "TEAM A"
opponent_team = "TEAM B"

total_overs = 20
target = None
innings_over = False

BACKGROUND = "#0B1120"
CARD = "#1E293B"
ACCENT = "#38BDF8"
SUCCESS = "#22C55E"
WARNING = "#F59E0B"
DANGER = "#EF4444"
TEXT = "#F8FAFC"

def save_state():

    state = {

        "total_runs": total_runs,
        "wickets": wickets,
        "balls": balls,

        "striker_name": striker_name,
        "non_striker_name": non_striker_name,

        "striker_runs": striker_runs,
        "striker_balls": striker_balls,
        "striker_fours": striker_fours,
        "striker_sixes": striker_sixes,

        "non_runs": non_runs,
        "non_balls": non_balls,
        "non_fours": non_fours,
        "non_sixes": non_sixes,

        "current_bowler": current_bowler,

        "bowlers": bowlers.copy(),

        "over_history": over_history.copy(),

        "batting_scorecard": batting_scorecard.copy(),

        "fall_of_wickets": fall_of_wickets.copy(),

        "wide_runs": wide_runs,
        "no_ball_runs": no_ball_runs,
        "bye_runs": bye_runs,
        "leg_bye_runs": leg_bye_runs,

        "partnership_runs": partnership_runs,
        "partnership_balls": partnership_balls,
        "innings_over": innings_over
    }

    undo_stack.append(state)
    
def setup_match():

    global striker_name
    global non_striker_name
    global current_bowler

    global team_name
    global opponent_team
    global total_overs
    global target

    team_name = simpledialog.askstring(
        "Match Setup",
        "Enter Batting Team:"
    )

    opponent_team = simpledialog.askstring(
        "Match Setup",
        "Enter Bowling Team:"
    )

    total_overs = simpledialog.askinteger(
        "Match Setup",
        "Enter Match Overs:"
    )

    target = simpledialog.askinteger(
        "Match Setup",
        "Enter Target (Cancel for 1st Innings):"
    )

    striker_name = simpledialog.askstring(
        "Match Setup",
        "Enter Striker Name:"
    )

    non_striker_name = simpledialog.askstring(
        "Match Setup",
        "Enter Non-Striker Name:"
    )

    current_bowler = simpledialog.askstring(
        "Match Setup",
        "Enter Opening Bowler:"
    )

    if not team_name:
        team_name = "TEAM A"

    if not opponent_team:
        opponent_team = "TEAM B"

    if not total_overs:
        total_overs = 20

    if not striker_name:
        striker_name = "Striker"

    if not non_striker_name:
        non_striker_name = "Non-Striker"

    if not current_bowler:
        current_bowler = "Bowler"

    bowlers[current_bowler] = {
        "balls": 0,
        "runs": 0,
        "wickets": 0
    }

# Main Window
root = tk.Tk()

setup_match()


# ==========================
# Scrollable Window
# ==========================

canvas = tk.Canvas(
    root,
    bg=BACKGROUND,
    highlightthickness=0
)

scrollbar = tk.Scrollbar(
    root,
    orient="vertical",
    command=canvas.yview
)

scrollable_frame = tk.Frame(
    canvas,
    bg=BACKGROUND
)

canvas_window = canvas.create_window(
    (0, 0),
    window=scrollable_frame,
    anchor="n"
)

canvas.configure(
    yscrollcommand=scrollbar.set
)

canvas.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.pack(
    side="right",
    fill="y"
)

header_label = tk.Label(
    scrollable_frame,
    text="🏏 CRICKET LIVE SCORER",
    font=("Segoe UI", 28, "bold"),
    bg=BACKGROUND,
    fg=ACCENT
)

header_label.pack(pady=15)

root.title("Cricket Scoreboard")
root.geometry("1200x800")
root.configure(bg="#0F172A")


# Score Card Frame
score_frame = tk.Frame(
    scrollable_frame,
    bg=CARD,
    width=700,
    height=400
)

score_frame.pack(pady=30)

score_frame.pack_propagate(False)

# Team Name
team_label = tk.Label(
    score_frame,
    text=team_name,
    font=("Segoe UI",20, "bold"),
    bg=CARD,
    fg=TEXT
)

team_label.pack(pady=(20,10))

match_info_label = tk.Label(
    score_frame,
    text=f"vs {opponent_team} | {total_overs} Overs",
    font=("Segoe UI",12),
    bg=CARD,
    fg=TEXT
)

match_info_label.pack()

if target:

    target_label = tk.Label(
        score_frame,
        text=f"Target: {target}",
        font=("Segoe UI",12,"bold"),
        bg=CARD,
        fg=WARNING
    )

    target_label.pack()

# Score Label
score_label = tk.Label(
    score_frame,
    text="0 / 0",
    font=("Segoe UI", 48, "bold"),
    bg=CARD,
    fg=SUCCESS
)

score_label.pack()

# Overs Label
overs_label = tk.Label(
    score_frame,
    text="Overs : 0.0",
    font=("Segoe UI", 14),
    bg=CARD,
    fg=TEXT
)

overs_label.pack(pady=5)

# Run Rate Label
rr_label = tk.Label(
    score_frame,
    text="RR : 0.00",
    font=("Segoe UI", 14),
    bg=CARD,
    fg=TEXT
)

rr_label.pack()


target_label = tk.Label(
    score_frame,
    text="Target : -",
    font=("Segoe UI",12,"bold"),
    bg=CARD,
    fg="#FBBF24"
)

target_label.pack(pady=(5,0))

need_label = tk.Label(
    score_frame,
    text="",
    font=("Segoe UI",11),
    bg=CARD,
    fg="#38BDF8"
)

need_label.pack()

balls_left_label = tk.Label(
    score_frame,
    text="",
    font=("Segoe UI",11),
    bg=CARD,
    fg="#38BDF8"
)

balls_left_label.pack()

rrr_label = tk.Label(
    score_frame,
    text="",
    font=("Segoe UI",11,"bold"),
    bg=CARD,
    fg="#EF4444"
)

rrr_label.pack(pady=(0,10))


def on_frame_configure(event):
    canvas.configure(
        scrollregion=canvas.bbox("all")
    )

scrollable_frame.bind(
    "<Configure>",
    on_frame_configure
)

def resize_canvas(event):

    canvas.itemconfig(
        canvas_window,
        width=event.width
    )

canvas.bind(
    "<Configure>",
    resize_canvas
)

def mouse_scroll(event):

    canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

canvas.bind_all(
    "<MouseWheel>",
    mouse_scroll
)
# ==========================
# Update Scoreboard
# ==========================

def update_scoreboard():
    score_label.config(text=f"{total_runs} / {wickets}")

    overs = balls // 6
    remaining_balls = balls % 6

    overs_label.config(
        text=f"Overs : {overs}.{remaining_balls}"
    )

    if balls > 0:
        rr = total_runs / (balls / 6)
    else:
        rr = 0

    rr_label.config(
        text=f"RR : {rr:.2f}"
    )
    
    # Chase Information
    if innings == 2 and target is not None:

        runs_needed = max(
            0,
            target - total_runs
        )

        balls_left = (total_overs * 6) - balls

        if balls_left > 0:
            rrr = (runs_needed * 6) / balls_left
        else:
            rrr = 0

        target_label.config(
            text=f"Target : {target}"
        )

        need_label.config(
            text=f"Need {runs_needed} Runs"
        )

        balls_left_label.config(
            text=f"Balls Left : {balls_left}"
        )

        rrr_label.config(
            text=f"RRR : {rrr:.2f}"
        )

    else:

        target_label.config(
            text="Target : -"
        )

        need_label.config(text="")
        balls_left_label.config(text="")
        rrr_label.config(text="")

def update_over_display():

    if len(over_history) == 0:

        over_label.config(text="-")

    else:

        over_label.config(
            text="   ".join(over_history[-20:])
        )



# ==========================
# Add Runs
# ==========================

def add_runs(runs):
    global total_runs, balls
    global striker_runs, striker_balls
    global striker_fours, striker_sixes
    global partnership_runs
    global partnership_balls
    if innings_over:
        return
    save_state()
    total_runs += runs
    balls += 1
    partnership_runs += runs
    partnership_balls += 1
    striker_runs += runs
    striker_balls += 1
    
    bowlers[current_bowler]["runs"] += runs
    bowlers[current_bowler]["balls"] += 1

    if runs == 4:
        striker_fours += 1
        
    if runs == 6:
        striker_sixes += 1
        

    over_history.append(str(runs))

    update_scoreboard()
    update_over_display()

# Odd runs
    if runs % 2 == 1:
        swap_strike()

    update_bowling_table()
    update_batting_table()
    update_partnership()

    if check_match_result():
        return

    if not check_innings_end():
        check_end_of_over()
 
def start_second_innings():

    global innings
    global innings_over

    global total_runs
    global wickets
    global balls

    global team_name
    global opponent_team

    global target
    
    global target_label

    # Target from first innings
    target = total_runs + 1

    # Swap teams
    team_name, opponent_team = (
        opponent_team,
        team_name
    )

    # Reset innings variables
    total_runs = 0
    wickets = 0
    balls = 0

    innings_over = False
    innings = 2

    # Clear trackers
    over_history.clear()
    fall_of_wickets.clear()
    batting_scorecard.clear()
    undo_stack.clear()

    # Reset extras
    global wide_runs
    global no_ball_runs
    global bye_runs
    global leg_bye_runs

    wide_runs = 0
    no_ball_runs = 0
    bye_runs = 0
    leg_bye_runs = 0

    # Reset partnership
    global partnership_runs
    global partnership_balls

    partnership_runs = 0
    partnership_balls = 0

    setup_second_innings()
    team_label.config(
        text=team_name
    )

    match_info_label.config(
        text=f"vs {opponent_team} | {total_overs} Overs"
    )

    if 'target_label' in globals():

        target_label.config(
            text=f"Target: {target}"
        )
def update_everything():

    update_scoreboard()
    update_batters()
    update_bowler()

    update_bowling_table()
    update_batting_table()

    update_extras()
    update_fow()
    update_partnership()

    update_over_display()
    

def setup_second_innings():

    global striker_name
    global non_striker_name
    global current_bowler

    striker_name = simpledialog.askstring(
        "Second Innings",
        "Enter New Striker:"
    )

    non_striker_name = simpledialog.askstring(
        "Second Innings",
        "Enter New Non-Striker:"
    )

    current_bowler = simpledialog.askstring(
        "Second Innings",
        "Enter Opening Bowler:"
    )

    bowlers.clear()

    bowlers[current_bowler] = {
        "balls":0,
        "runs":0,
        "wickets":0
    }

    reset_batter_stats()

    update_everything()


def reset_batter_stats():

    global striker_runs
    global striker_balls
    global striker_fours
    global striker_sixes

    global non_runs
    global non_balls
    global non_fours
    global non_sixes

    striker_runs = 0
    striker_balls = 0
    striker_fours = 0
    striker_sixes = 0

    non_runs = 0
    non_balls = 0
    non_fours = 0
    non_sixes = 0
    
   
# ==========================
# Add Wicket
# ==========================
def add_wicket():

    global wickets, balls
    global partnership_runs
    global partnership_balls
    global innings_over
    global first_innings_summary

    if innings_over:
        return

    if wickets >= 10:
        return

    save_state()

    wickets += 1
    balls += 1

    bowlers[current_bowler]["wickets"] += 1
    bowlers[current_bowler]["balls"] += 1

    over_history.append("W")

    # Save dismissed batter
    batting_scorecard.append({
        "name": striker_name,
        "runs": striker_runs,
        "balls": striker_balls,
        "fours": striker_fours,
        "sixes": striker_sixes
    })

    update_full_batting_scorecard()

    overs_text = f"{balls//6}.{balls%6}"

    out_batter = striker_name

    fall_of_wickets.append(
        f"{wickets}-{total_runs} "
        f"({out_batter}, {overs_text})"
    )

    partnership_runs = 0
    partnership_balls = 0

    update_scoreboard()
    update_over_display()
    update_bowler()
    update_bowling_table()
    update_partnership()
    update_fow()
    update_batting_table()

    # ==========================
    # ALL OUT
    # ==========================
    if wickets == 10:

        innings_over = True

        messagebox.showinfo(
            "Innings Over",
            f"{team_name} All Out for {total_runs}"
        )

        # FIRST INNINGS ALL OUT
        if innings == 1:

            batting_copy = batting_scorecard.copy()

            if not any(
                b["name"] == non_striker_name
                for b in batting_copy
            ):
                batting_copy.append({
                    "name": non_striker_name,
                    "runs": non_runs,
                    "balls": non_balls,
                    "fours": non_fours,
                    "sixes": non_sixes
                })

            first_innings_summary = {
                "team": team_name,
                "runs": total_runs,
                "wickets": wickets,
                "overs": f"{balls//6}.{balls%6}",
                "batting": batting_copy,
                "bowling": bowlers.copy(),
                "fow": fall_of_wickets.copy(),
                "extras": {
                    "wd": wide_runs,
                    "nb": no_ball_runs,
                    "bye": bye_runs,
                    "lb": leg_bye_runs
                }
            }

            answer = messagebox.askyesno(
                "1st Innings Complete",
                f"{team_name} scored "
                f"{total_runs}/{wickets}\n\n"
                f"Start 2nd Innings?"
            )

            if answer:
                start_second_innings()

        # SECOND INNINGS ALL OUT
        else:

            if total_runs >= target:

                wickets_left = 10 - wickets

                messagebox.showinfo(
                    "Match Result",
                    f"{team_name} WON BY "
                    f"{wickets_left} WICKETS!"
                )

            else:

                margin = target - total_runs - 1

                messagebox.showinfo(
                    "Match Result",
                    f"{opponent_team} WON BY "
                    f"{margin} RUNS!"
                )

        return

    # New batter only if innings continues
    new_batter()

    if not check_innings_end():
        check_end_of_over()
    
def new_batter():

    global striker_name
    global striker_runs
    global striker_balls
    global striker_fours
    global striker_sixes

    batter_name = simpledialog.askstring(
        "New Batter",
        "Enter New Batter Name:"
    )

    if not batter_name:

        batter_name = f"Batter {wickets + 1}"

    striker_name = batter_name

    striker_runs = 0
    striker_balls = 0
    striker_fours = 0
    striker_sixes = 0

    update_batters()
    update_batting_table()

# ==========================
# Wide
# ==========================

def add_wide():

    global total_runs
    global wide_runs
    if innings_over:
        return
    save_state()
    extra_runs = simpledialog.askinteger(
        "Wide",
        "Additional runs after wide?"
    )

    if extra_runs is None:
        return

    total_runs += (1 + extra_runs)
    wide_runs += (1 + extra_runs)

    if extra_runs == 0:
        over_history.append("WD")
    else:
        over_history.append(f"WD+{extra_runs}")
        
    bowlers[current_bowler]["runs"] += (1 + extra_runs)

    update_scoreboard()
    update_over_display()
    update_bowler()
    update_bowling_table()
    update_extras()
    if check_match_result():
        return

def update_batters():

    striker_sr = 0
    non_sr = 0

    if striker_balls > 0:
        striker_sr = (
            striker_runs / striker_balls
        ) * 100

    if non_balls > 0:
        non_sr = (
            non_runs / non_balls
        ) * 100

    striker_label.config(
        text=
        f"{striker_name} *\n"
        f"{striker_runs} ({striker_balls})\n"
        f"4s:{striker_fours} 6s:{striker_sixes}\n"
        f"SR:{striker_sr:.2f}"
    )

    non_striker_label.config(
        text=
        f"{non_striker_name}\n"
        f"{non_runs} ({non_balls})\n"
        f"4s:{non_fours} 6s:{non_sixes}\n"
        f"SR:{non_sr:.2f}"
    )
    update_batting_table()
    
def update_bowler():

    stats = bowlers[current_bowler]

    balls = stats["balls"]
    runs = stats["runs"]
    wickets = stats["wickets"]

    overs = f"{balls // 6}.{balls % 6}"

    eco = 0

    if balls > 0:
        eco = runs / (balls / 6)

    bowler_label.config(
        text=f"{current_bowler}\n"
             f"{overs} - {runs} - {wickets}\n"
             f"Eco: {eco:.2f}"
    )
# ==========================
# No Ball
# ==========================

def add_no_ball():
    global total_runs
    global no_ball_runs
    if innings_over:
        return
    save_state()
    runs = simpledialog.askinteger(
        "No Ball",
        "Runs scored after the no ball?"
    )

    if runs is None:
        return

    total_runs += (1 + runs)
    no_ball_runs += (1 + runs)
    bowlers[current_bowler]["runs"] += (1 + runs)

    if runs == 0:
        over_history.append("NB")
    else:
        over_history.append(f"NB+{runs}")

    update_scoreboard()
    update_over_display()
    update_bowling_table()
    update_extras()
    update_bowler()
    
    if check_match_result():
        return

# ==========================
# Bye
# ==========================

def add_bye():
    global total_runs, balls
    global bye_runs
    global partnership_runs
    global partnership_balls
    if innings_over:
        return
    save_state()
    runs = simpledialog.askinteger(
        "Bye",
        "Enter Bye Runs:"
    )

    if runs is None:
        return

    if runs % 2 == 1:
        swap_strike()

    total_runs += runs
    partnership_runs += runs
    partnership_balls += 1
    balls += 1

    bye_runs += runs

    over_history.append(f"B{runs}")

    update_scoreboard()
    update_over_display()
    
    update_extras()
    update_partnership()

    if check_match_result():
        return

    if not check_innings_end():
        check_end_of_over()
    
def undo_last_ball():

    global total_runs
    global wickets
    global balls
    global innings_over

    global striker_name
    global non_striker_name

    global striker_runs
    global striker_balls
    global striker_fours
    global striker_sixes

    global non_runs
    global non_balls
    global non_fours
    global non_sixes

    global current_bowler

    global bowlers
    global over_history

    global batting_scorecard
    global fall_of_wickets

    global wide_runs
    global no_ball_runs
    global bye_runs
    global leg_bye_runs

    global partnership_runs
    global partnership_balls

    if len(undo_stack) == 0:
        messagebox.showinfo(
            "Undo",
            "Nothing to undo"
        )
        return

    state = undo_stack.pop()

    total_runs = state["total_runs"]
    wickets = state["wickets"]
    balls = state["balls"]

    striker_name = state["striker_name"]
    non_striker_name = state["non_striker_name"]

    striker_runs = state["striker_runs"]
    striker_balls = state["striker_balls"]
    striker_fours = state["striker_fours"]
    striker_sixes = state["striker_sixes"]

    non_runs = state["non_runs"]
    non_balls = state["non_balls"]
    non_fours = state["non_fours"]
    non_sixes = state["non_sixes"]

    current_bowler = state["current_bowler"]

    bowlers = state["bowlers"]

    over_history = state["over_history"]

    batting_scorecard = state["batting_scorecard"]

    fall_of_wickets = state["fall_of_wickets"]

    wide_runs = state["wide_runs"]
    no_ball_runs = state["no_ball_runs"]
    bye_runs = state["bye_runs"]
    leg_bye_runs = state["leg_bye_runs"]

    partnership_runs = state["partnership_runs"]
    partnership_balls = state["partnership_balls"]
    innings_over = state["innings_over"]
    
    update_scoreboard()
    update_batters()
    update_bowler()
    update_over_display()
    update_bowling_table()
    update_batting_table()
    update_extras()
    update_fow()
    update_partnership()

# ==========================
# Leg Bye
# ==========================

def add_leg_bye():
    global total_runs, balls
    global leg_bye_runs
    global partnership_runs
    global partnership_balls
    if innings_over:
        return
    save_state()
    runs = simpledialog.askinteger(
        "Leg Bye",
        "Enter Leg Bye Runs:"
    )

    if runs is None:
        return

    if runs % 2 == 1:
        swap_strike()

    total_runs += runs
    partnership_runs += runs
    partnership_balls += 1
    balls += 1
    leg_bye_runs += runs

    over_history.append(f"LB{runs}")

    update_scoreboard()
    update_over_display()
    
    update_extras()
    update_partnership()

    if check_match_result():
        return

    if not check_innings_end():
        check_end_of_over()
    
def swap_strike():
    global striker_name, non_striker_name
    global striker_runs, non_runs
    global striker_balls, non_balls
    global striker_fours, non_fours
    global striker_sixes, non_sixes

    striker_name, non_striker_name = (
        non_striker_name,
        striker_name
    )

    striker_runs, non_runs = (
        non_runs,
        striker_runs
    )

    striker_balls, non_balls = (
        non_balls,
        striker_balls
    )

    striker_fours, non_fours = (
        non_fours,
        striker_fours
    )

    striker_sixes, non_sixes = (
        non_sixes,
        striker_sixes
    )

    update_batters()
    update_batting_table()
    
def change_bowler():

    global current_bowler

    name = simpledialog.askstring(
        "Change Bowler",
        "Enter Bowler Name:"
    )

    if not name:
        return

    if name not in bowlers:

        bowlers[name] = {
            "balls": 0,
            "runs": 0,
            "wickets": 0
        }

    current_bowler = name

    update_bowler()
    update_bowling_table()
    
def check_end_of_over():

    if balls > 0 and balls % 6 == 0:

        # Add Over Separator
        over_history.append("|")

        swap_strike()

        update_batters()

        messagebox.showinfo(
            "Over Complete",
            "Select Next Bowler"
        )

        change_bowler()

def update_bowling_table():

    global bowling_rows

    # Clear old rows
    for row in bowling_rows:

        for widget in row:
            widget.destroy()

    bowling_rows.clear()

    row_num = 2

    for bowler, stats in bowlers.items():

        overs = (
            f"{stats['balls']//6}."
            f"{stats['balls']%6}"
        )

        eco = 0

        if stats["balls"] > 0:

            eco = (
                stats["runs"] /
                (stats["balls"] / 6)
            )

        values = [
            bowler,
            overs,
            stats["runs"],
            stats["wickets"],
            f"{eco:.2f}"
        ]

        row_widgets = []

        for col, value in enumerate(values):

            lbl = tk.Label(
                bowling_table_frame,
                text=str(value),
                font=("Segoe UI",11),
                bg=CARD,
                fg=SUCCESS if bowler == current_bowler else TEXT,
                width=12
            )

            lbl.grid(
                row=row_num,
                column=col,
                padx=10,
                pady=5
            )

            row_widgets.append(lbl)

        bowling_rows.append(row_widgets)

        row_num += 1

def update_batting_table():

    striker_sr = 0
    non_sr = 0

    if striker_balls:
        striker_sr = (
            striker_runs /
            striker_balls
        ) * 100

    if non_balls:
        non_sr = (
            non_runs /
            non_balls
        ) * 100

    striker_name_lbl.config(
        text=f"🏏 {striker_name}"
    )

    striker_runs_lbl.config(
        text=striker_runs
    )

    striker_balls_lbl.config(
        text=striker_balls
    )

    striker_fours_lbl.config(
        text=striker_fours
    )

    striker_sixes_lbl.config(
        text=striker_sixes
    )

    striker_sr_lbl.config(
        text=f"{striker_sr:.2f}"
    )

    non_name_lbl.config(
        text=non_striker_name
    )

    non_runs_lbl.config(
        text=non_runs
    )

    non_balls_lbl.config(
        text=non_balls
    )

    non_fours_lbl.config(
        text=non_fours
    )

    non_sixes_lbl.config(
        text=non_sixes
    )

    non_sr_lbl.config(
        text=f"{non_sr:.2f}"
    )
    
def update_extras():

    total_extras = (
        wide_runs +
        no_ball_runs +
        bye_runs +
        leg_bye_runs
    )

    wd_label.config(text=str(wide_runs))
    nb_label.config(text=str(no_ball_runs))
    bye_label.config(text=str(bye_runs))
    lb_label.config(text=str(leg_bye_runs))

    total_extras_label.config(
        text=f"TOTAL EXTRAS : {total_extras}"
    )
    
def update_fow():

    if len(fall_of_wickets) == 0:

        fow_display.config(
            text="No wickets yet"
        )

        return

    text = ""

    for i, wicket in enumerate(
        fall_of_wickets,
        start=1
    ):

        text += (
            f"🏏 W{i}   "
            f"{wicket}\n"
        )

    fow_display.config(text=text)
    
def update_partnership():

    partnership_names_label.config(
        text=f"{striker_name} + {non_striker_name}"
    )

    partnership_runs_label.config(
        text=str(partnership_runs)
    )

    partnership_balls_label.config(
        text=str(partnership_balls)
    )
def check_match_result():

    global innings_over

    if innings == 2 and target is not None:

        if total_runs >= target:

            innings_over = True

            wickets_left = 10 - wickets

            messagebox.showinfo(
                "Match Result",
                f"{team_name} WON BY {wickets_left} WICKETS!"
            )

            return True

    return False
    
def check_innings_end():

    global innings_over
    global first_innings_summary

    max_balls = total_overs * 6

    if balls >= max_balls:

        if not innings_over:

            innings_over = True

            # ==========================
            # FIRST INNINGS ENDS
            # ==========================
            if innings == 1:

                batting_copy = batting_scorecard.copy()

                current_batters = [
                    striker_name,
                    non_striker_name
                ]

                for batter_name in current_batters:

                    if batter_name == striker_name:

                        batter_data = {
                            "name": striker_name,
                            "runs": striker_runs,
                            "balls": striker_balls,
                            "fours": striker_fours,
                            "sixes": striker_sixes
                        }

                    else:

                        batter_data = {
                            "name": non_striker_name,
                            "runs": non_runs,
                            "balls": non_balls,
                            "fours": non_fours,
                            "sixes": non_sixes
                        }

                    if not any(
                        b["name"] == batter_name
                        for b in batting_copy
                    ):
                        batting_copy.append(
                            batter_data
                        )

                first_innings_summary = {
                    "team": team_name,
                    "runs": total_runs,
                    "wickets": wickets,
                    "overs": f"{balls//6}.{balls%6}",
                    "batting": batting_copy,
                    "bowling": bowlers.copy(),
                    "fow": fall_of_wickets.copy(),
                    "extras": {
                        "wd": wide_runs,
                        "nb": no_ball_runs,
                        "bye": bye_runs,
                        "lb": leg_bye_runs
                    }
                }

                answer = messagebox.askyesno(
                    "1st Innings Complete",
                    f"{team_name} scored "
                    f"{total_runs}/{wickets}\n\n"
                    f"Start 2nd Innings?"
                )

                if answer:
                    start_second_innings()

            # ==========================
            # SECOND INNINGS ENDS
            # ==========================
            else:

                if total_runs >= target:

                    wickets_left = 10 - wickets

                    messagebox.showinfo(
                        "Match Result",
                        f"{team_name} WON BY "
                        f"{wickets_left} WICKETS!"
                    )

                else:

                    margin = target - total_runs - 1

                    messagebox.showinfo(
                        "Match Result",
                        f"{opponent_team} WON BY "
                        f"{margin} RUNS!"
                    )

        return True

    return False

def add_run_out():

    global total_runs
    global wickets
    global balls
    global non_runs
    global non_balls
    global non_fours
    global non_sixes

    global non_striker_name

    global striker_runs
    global striker_balls

    global partnership_runs
    global partnership_balls

    global innings_over
    global first_innings_summary

    if innings_over:
        return

    runs = simpledialog.askinteger(
        "Run Out",
        "Runs completed before wicket?"
    )

    if runs is None:
            return

    out_choice = simpledialog.askstring(
        "Run Out",
        "Who got out?\n\nType:\nS = Striker\nN = Non-Striker"
    )

    if out_choice is None:
        return

    out_choice = out_choice.upper()

    if runs is None:
        return

    save_state()

    if out_choice == "N":

        out_batter = non_striker_name

        dismissed_runs = non_runs
        dismissed_balls = non_balls
        dismissed_fours = non_fours
        dismissed_sixes = non_sixes

    else:

        out_batter = striker_name

        dismissed_runs = striker_runs
        dismissed_balls = striker_balls
        dismissed_fours = striker_fours
        dismissed_sixes = striker_sixes

    total_runs += runs
    wickets += 1
    balls += 1

    striker_runs += runs
    striker_balls += 1

    partnership_runs += runs
    partnership_balls += 1

    bowlers[current_bowler]["balls"] += 1

    over_history.append(f"{runs}+RO")

    batting_scorecard.append({
        "name": out_batter,
        "runs": dismissed_runs,
        "balls": dismissed_balls,
        "fours": dismissed_fours,
        "sixes": dismissed_sixes
    })

    update_full_batting_scorecard()

    overs_text = f"{balls//6}.{balls%6}"

    fall_of_wickets.append(
        f"{wickets}-{total_runs} "
        f"({out_batter}, {overs_text})"
    )

    partnership_runs = 0
    partnership_balls = 0

    update_scoreboard()
    update_over_display()
    update_bowler()
    update_bowling_table()
    update_batting_table()
    update_fow()
    update_partnership()

    # ==========================
    # ALL OUT
    # ==========================
    if wickets == 10:

        innings_over = True

        messagebox.showinfo(
            "Innings Over",
            f"{team_name} All Out for {total_runs}"
        )

        # FIRST INNINGS ALL OUT
        if innings == 1:

            batting_copy = batting_scorecard.copy()

            if not any(
                b["name"] == non_striker_name
                for b in batting_copy
            ):
                batting_copy.append({
                    "name": non_striker_name,
                    "runs": non_runs,
                    "balls": non_balls,
                    "fours": non_fours,
                    "sixes": non_sixes
                })

            first_innings_summary = {
                "team": team_name,
                "runs": total_runs,
                "wickets": wickets,
                "overs": f"{balls//6}.{balls%6}",
                "batting": batting_copy,
                "bowling": bowlers.copy(),
                "fow": fall_of_wickets.copy(),
                "extras": {
                    "wd": wide_runs,
                    "nb": no_ball_runs,
                    "bye": bye_runs,
                    "lb": leg_bye_runs
                }
            }

            answer = messagebox.askyesno(
                "1st Innings Complete",
                f"{team_name} scored "
                f"{total_runs}/{wickets}\n\n"
                f"Start 2nd Innings?"
            )

            if answer:
                start_second_innings()

        # SECOND INNINGS ALL OUT
        else:

            if total_runs >= target:

                wickets_left = 10 - wickets

                messagebox.showinfo(
                    "Match Result",
                    f"{team_name} WON BY "
                    f"{wickets_left} WICKETS!"
                )

            else:

                margin = target - total_runs - 1

                messagebox.showinfo(
                    "Match Result",
                    f"{opponent_team} WON BY "
                    f"{margin} RUNS!"
                )

        return

    # New batter only if innings continues
    if out_choice == "N":

        new_name = simpledialog.askstring(
            "New Batter",
            "Enter new batter name:"
        )

        if new_name:

            non_striker_name = new_name
            non_runs = 0
            non_balls = 0
            non_fours = 0
            non_sixes = 0

    else:

        new_batter()

    if check_match_result():
        return

    if not check_innings_end():
        check_end_of_over()
        

def update_full_batting_scorecard():

    global batting_history_rows

    for row in batting_history_rows:

        for widget in row:
            widget.destroy()

    batting_history_rows.clear()

    row_num = 2

    for batter in batting_scorecard:

        sr = 0

        if batter["balls"] > 0:

            sr = (
                batter["runs"] /
                batter["balls"]
            ) * 100

        values = [
            batter["name"],
            batter["runs"],
            batter["balls"],
            batter["fours"],
            batter["sixes"],
            f"{sr:.2f}"
        ]

        widgets = []

        for col, value in enumerate(values):

            lbl = tk.Label(
                full_batting_frame,
                text=str(value),
                font=("Segoe UI",11),
                bg=CARD,
                fg=TEXT,
                width=15
            )

            lbl.grid(
                row=row_num,
                column=col,
                pady=3
            )

            widgets.append(lbl)

        batting_history_rows.append(widgets)

        row_num += 1
# =====================================
# Run Buttons Frame
# =====================================

buttons_frame = tk.Frame(
    scrollable_frame,
    bg=BACKGROUND
)

buttons_frame.pack(pady=20)

# First Row
btn_0 = tk.Button(
    buttons_frame,
    text="0",
    width=4,
    height=2,
    font=("Segoe UI", 14, "bold"),
    bg=ACCENT,
    fg=TEXT,
    command=lambda: add_runs(0)
)
btn_0.grid(row=0, column=0, padx=10, pady=10)

btn_1 = tk.Button(
    buttons_frame,
    text="1",
    width=4,
    height=2,
    font=("Segoe UI", 14, "bold"),
    bg=ACCENT,
    fg=TEXT,
    command=lambda: add_runs(1)
)
btn_1.grid(row=0, column=1, padx=10, pady=10)

btn_2 = tk.Button(
    buttons_frame,
    text="2",
    width=4,
    height=2,
    font=("Segoe UI", 14, "bold"),
    bg=ACCENT,
    fg=TEXT,
    command=lambda: add_runs(2)
)
btn_2.grid(row=0, column=2, padx=10, pady=10)

btn_3 = tk.Button(
    buttons_frame,
    text="3",
    width=4,
    height=2,
    font=("Segoe UI", 14, "bold"),
    bg=ACCENT,
    fg=TEXT,
    command=lambda: add_runs(3)
)
btn_3.grid(row=0, column=3, padx=10, pady=10)

# Second Row
btn_4 = tk.Button(
    buttons_frame,
    text="4",
    width=4,
    height=2,
    font=("Segoe UI", 14, "bold"),
    bg=SUCCESS,
    fg=TEXT,
    command=lambda: add_runs(4)
)
btn_4.grid(row=0, column=4, padx=10, pady=10)


btn_6 = tk.Button(
    buttons_frame,
    text="6",
    width=4,
    height=2,
    font=("Segoe UI", 14, "bold"),
    bg=WARNING,
    fg=TEXT,
    command=lambda: add_runs(6)
)
btn_6.grid(row=0, column=5, padx=10, pady=10)

btn_w = tk.Button(
    buttons_frame,
    text="W",
    width=4,
    height=2,
    font=("Segoe UI",14,"bold"),
    bg=DANGER,
    fg=TEXT,
    command=add_wicket
)
btn_w.grid(row=0, column=6, padx=10, pady=10)

# Third Row

btn_wd = tk.Button(
    buttons_frame,
    text="WD",
    width=4,
    height=2,
    font=("Segoe UI",14,"bold"),
    bg="#8B5CF6",
    fg=TEXT,
    command=add_wide
)

btn_wd.grid(row=0, column=7, padx=10, pady=10)

btn_bye = tk.Button(
    buttons_frame,
    text="BYE",
    width=4,
    height=2,
    font=("Segoe UI",14,"bold"),
    bg="#14B8A6",
    fg=TEXT,
    command=add_bye
)
btn_bye.grid(row=0, column=8, padx=10, pady=10)

btn_lb = tk.Button(
    buttons_frame,
    text="LB",
    width=4,
    height=2,
    font=("Segoe UI",14,"bold"),
    bg="#14B8A6",
    fg=TEXT,
    command=add_leg_bye
)

btn_lb.grid(row=0, column=9, padx=10, pady=10)

btn_nb = tk.Button(
    buttons_frame,
    text="NB",
    width=4,
    height=2,
    font=("Segoe UI",14,"bold"),
    bg="#A855F7",
    fg=TEXT,
    command=add_no_ball
)
btn_nb.grid(row=0, column=10, padx=10, pady=10)

btn_ro = tk.Button(
    buttons_frame,
    text="RO",
    width=8,
    height=2,
    font=("Segoe UI",14,"bold"),
    bg="#DC2626",
    fg="white",
    command=add_run_out
)

btn_ro.grid(row=0,column=11,padx=10,pady=10)

btn_change_bowler = tk.Button(
    scrollable_frame,
    text="CHANGE BOWLER",
    font=("Segoe UI",12,"bold"),
    bg="#9333EA",
    fg=TEXT,
    command=change_bowler
)

btn_change_bowler.pack(pady=10)

btn_undo = tk.Button(
    buttons_frame,
    text="UNDO",
    width=8,
    height=2,
    font=("Segoe UI",12,"bold"),
    bg="#DC2626",
    fg=TEXT,
    command=undo_last_ball
)

btn_undo.grid(
    row=0,
    column=12,
    padx=10,
    pady=10
)

# =====================================
# This Over Frame
# =====================================

over_frame = tk.Frame(
    scrollable_frame,
    bg=CARD,
    width=750,
    height=100
)

over_frame.pack(pady=20)
over_frame.pack_propagate(False)

over_title = tk.Label(
    over_frame,
    text="THIS OVER",
    font=("Segoe UI", 9, "bold"),
    bg=CARD,
    fg=TEXT
)

over_title.pack(pady=(10,5))

over_label = tk.Label(
    over_frame,
    text="-",
    font=("Segoe UI", 20, "bold"),
    bg=CARD,
    fg=SUCCESS
)

over_label.pack(pady=(5,15))

player_frame = tk.Frame(
    scrollable_frame,
    bg=BACKGROUND
)

player_frame.pack(pady=10)

batting_title = tk.Label(
    scrollable_frame,
    text="BATTING SCORECARD",
    font=("Segoe UI",20,"bold"),
    bg=BACKGROUND,
    fg=ACCENT
)

batting_title.pack(pady=(20,5))

batting_table_frame = tk.Frame(
    scrollable_frame,
    bg=CARD,
    width=950,
    height=220,
    padx=20,
    pady=20
)

batting_table_frame.pack(pady=15)
batting_table_frame.pack_propagate(False)

full_batting_frame = tk.Frame(
    scrollable_frame,
    bg=CARD,
    width=950,
    height=400
)

full_batting_frame.pack(pady=15)
full_batting_frame.pack_propagate(False)
# ==========================
# FULL BATTING SCORECARD
# ==========================

tk.Label(
    full_batting_frame,
    text="FULL BATTING SCORECARD",
    font=("Segoe UI",18,"bold"),
    bg=CARD,
    fg=ACCENT
).grid(
    row=0,
    column=0,
    columnspan=6,
    pady=15
)

columns = [
    "Batter",
    "Runs",
    "Balls",
    "4s",
    "6s",
    "SR"
]

for col, text in enumerate(columns):

    tk.Label(
        full_batting_frame,
        text=text,
        font=("Segoe UI",12,"bold"),
        bg=CARD,
        fg=ACCENT,
        width=15
    ).grid(
        row=1,
        column=col,
        pady=5
    )

# Storage for batting rows
batting_history_rows = []


header_font = ("Segoe UI", 12, "bold")

tk.Label(
    batting_table_frame,
    text="Batter",
    font=header_font,
    bg=CARD,
    fg=ACCENT
).grid(row=0, column=0, padx=20, pady=10)

tk.Label(
    batting_table_frame,
    text="Runs",
    font=header_font,
    bg=CARD,
    fg=ACCENT
).grid(row=0, column=1, padx=20)

tk.Label(
    batting_table_frame,
    text="Balls",
    font=header_font,
    bg=CARD,
    fg=ACCENT
).grid(row=0, column=2, padx=20)

tk.Label(
    batting_table_frame,
    text="4s",
    font=header_font,
    bg=CARD,
    fg=ACCENT
).grid(row=0, column=3, padx=20)

tk.Label(
    batting_table_frame,
    text="6s",
    font=header_font,
    bg=CARD,
    fg=ACCENT
).grid(row=0, column=4, padx=20)

tk.Label(
    batting_table_frame,
    text="SR",
    font=header_font,
    bg=CARD,
    fg=ACCENT
).grid(row=0, column=5, padx=20)

striker_name_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI",11),
    width=20,
    anchor="w"
)
striker_name_lbl.grid(row=1,column=0,padx=10,pady=5)

striker_runs_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=SUCCESS,
    font=("Segoe UI",11),
    width=8
)
striker_runs_lbl.grid(row=1,column=1)

striker_balls_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI",11),
    width=8
)
striker_balls_lbl.grid(row=1,column=2)

striker_fours_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI",11),
    width=8
)
striker_fours_lbl.grid(row=1,column=3)

striker_sixes_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=WARNING,
    font=("Segoe UI",11),
    width=8
)
striker_sixes_lbl.grid(row=1,column=4)

striker_sr_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=ACCENT,
    font=("Segoe UI",11),
    width=10
)
striker_sr_lbl.grid(row=1,column=5)

non_name_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI",11),
    width=20,
    anchor="w"
)
non_name_lbl.grid(row=2,column=0,padx=10,pady=5)

non_runs_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=SUCCESS,
    font=("Segoe UI",11),
    width=8
)
non_runs_lbl.grid(row=2,column=1)

non_balls_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI",11),
    width=8
)
non_balls_lbl.grid(row=2,column=2)

non_fours_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=TEXT,
    font=("Segoe UI",11),
    width=8
)
non_fours_lbl.grid(row=2,column=3)

non_sixes_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=WARNING,
    font=("Segoe UI",11),
    width=8
)
non_sixes_lbl.grid(row=2,column=4)

non_sr_lbl = tk.Label(
    batting_table_frame,
    bg=CARD,
    fg=ACCENT,
    font=("Segoe UI",11),
    width=10
)
non_sr_lbl.grid(row=2,column=5)


extras_frame = tk.Frame(
    scrollable_frame,
    bg=CARD,
    width=900,
    height=280
)

extras_frame.pack(pady=15)
extras_frame.pack_propagate(False)

extras_title = tk.Label(
    extras_frame,
    text="EXTRAS SUMMARY",
    font=("Segoe UI",20,"bold"),
    bg=CARD,
    fg=ACCENT
)

extras_title.pack(pady=(15,10))

extras_stats_frame = tk.Frame(
    extras_frame,
    bg=CARD
)

extras_stats_frame.pack(pady=10)

extras_label = tk.Label(
    extras_frame,
    text="",
    font=("Consolas",12),
    bg=CARD,
    fg=TEXT,
    justify="left"
)

extras_label.pack()

wd_card = tk.Frame(
    extras_stats_frame,
    bg="#2563EB",
    width=150,
    height=100
)

wd_card.grid(row=0,column=0,padx=10)

wd_card.pack_propagate(False)

tk.Label(
    wd_card,
    text="WD",
    font=("Segoe UI",16,"bold"),
    bg="#2563EB",
    fg="white"
).pack(pady=(15,5))

wd_label = tk.Label(
    wd_card,
    text="0",
    font=("Segoe UI",24,"bold"),
    bg="#2563EB",
    fg="white"
)

wd_label.pack()

nb_card = tk.Frame(
    extras_stats_frame,
    bg="#F59E0B",
    width=150,
    height=100
)

nb_card.grid(row=0,column=1,padx=10)

nb_card.pack_propagate(False)

tk.Label(
    nb_card,
    text="NB",
    font=("Segoe UI",16,"bold"),
    bg="#F59E0B",
    fg="white"
).pack(pady=(15,5))

nb_label = tk.Label(
    nb_card,
    text="0",
    font=("Segoe UI",24,"bold"),
    bg="#F59E0B",
    fg="white"
)

nb_label.pack()

bye_card = tk.Frame(
    extras_stats_frame,
    bg="#22C55E",
    width=150,
    height=100
)

bye_card.grid(row=0,column=2,padx=10)

bye_card.pack_propagate(False)

tk.Label(
    bye_card,
    text="BYE",
    font=("Segoe UI",16,"bold"),
    bg="#22C55E",
    fg="white"
).pack(pady=(15,5))

bye_label = tk.Label(
    bye_card,
    text="0",
    font=("Segoe UI",24,"bold"),
    bg="#22C55E",
    fg="white"
)

bye_label.pack()

lb_card = tk.Frame(
    extras_stats_frame,
    bg="#8B5CF6",
    width=150,
    height=100
)

lb_card.grid(row=0,column=3,padx=10)

lb_card.pack_propagate(False)

tk.Label(
    lb_card,
    text="LB",
    font=("Segoe UI",16,"bold"),
    bg="#8B5CF6",
    fg="white"
).pack(pady=(15,5))

lb_label = tk.Label(
    lb_card,
    text="0",
    font=("Segoe UI",24,"bold"),
    bg="#8B5CF6",
    fg="white"
)

lb_label.pack()

total_extras_label = tk.Label(
    extras_frame,
    text="TOTAL EXTRAS : 0",
    font=("Segoe UI",18,"bold"),
    bg=CARD,
    fg=SUCCESS
)

total_extras_label.pack(pady=15)

fow_frame = tk.Frame(
    scrollable_frame,
    bg=CARD,
    width=900,
    height=280
)

fow_frame.pack(pady=15)
fow_frame.pack_propagate(False)

fow_title = tk.Label(
    fow_frame,
    text="FALL OF WICKETS",
    font=("Segoe UI",20,"bold"),
    bg=CARD,
    fg="#EF4444"
)

fow_title.pack(pady=(15,10))

fow_display = tk.Label(
    fow_frame,
    text="No wickets yet",
    font=("Segoe UI",12),
    bg=CARD,
    fg=TEXT,
    justify="left"
)

fow_display.pack()

partnership_frame = tk.Frame(
    scrollable_frame,
    bg=CARD,
    width=900,
    height=180,
    padx=20,
    pady=20
)

partnership_frame.pack(pady=15)
partnership_frame.pack_propagate(False)

partnership_stats_frame = tk.Frame(
    partnership_frame,
    bg=CARD
)

partnership_stats_frame.pack(pady=15)

runs_card = tk.Frame(
    partnership_stats_frame,
    bg="#22C55E",
    width=140,
    height=90
)

runs_card.grid(row=0,column=0,padx=15)

runs_card.pack_propagate(False)

tk.Label(
    runs_card,
    text="RUNS",
    font=("Segoe UI",12,"bold"),
    bg="#22C55E",
    fg="white"
).pack(pady=(10,5))

partnership_runs_label = tk.Label(
    runs_card,
    text="0",
    font=("Segoe UI",24,"bold"),
    bg="#22C55E",
    fg="white"
)

partnership_runs_label.pack()

balls_card = tk.Frame(
    partnership_stats_frame,
    bg="#3B82F6",
    width=140,
    height=90
)

balls_card.grid(row=0,column=1,padx=15)

balls_card.pack_propagate(False)

tk.Label(
    balls_card,
    text="BALLS",
    font=("Segoe UI",12,"bold"),
    bg="#3B82F6",
    fg="white"
).pack(pady=(10,5))

partnership_balls_label = tk.Label(
    balls_card,
    text="0",
    font=("Segoe UI",24,"bold"),
    bg="#3B82F6",
    fg="white"
)

partnership_balls_label.pack()

partnership_title = tk.Label(
    partnership_frame,
    text="CURRENT PARTNERSHIP",
    font=("Segoe UI",16,"bold"),
    bg=CARD,
    fg=TEXT
)

partnership_title.pack()

partnership_names_label = tk.Label(
    partnership_frame,
    text="Virat Kohli + Rajat Patidar",
    font=("Segoe UI",16,"bold"),
    bg=CARD,
    fg=TEXT
)

partnership_names_label.pack(pady=10)


bowling_table_frame = tk.Frame(
    scrollable_frame,
    bg=CARD,
    width=900,
    height=250,
    padx=20,
    pady=20
)

bowling_table_frame.pack(pady=15)
bowling_table_frame.pack_propagate(False)

bowling_title = tk.Label(
    bowling_table_frame,
    text="BOWLING SCORECARD",
    font=("Segoe UI", 16, "bold"),
    bg=CARD,
    fg=TEXT
)

bowling_title.grid(
    row=0,
    column=0,
    columnspan=5,
    pady=(0,15)
)

header_font = ("Segoe UI", 12, "bold")

headers = ["Bowler", "Overs", "Runs", "Wkts", "Eco"]

for col, text in enumerate(headers):

    tk.Label(
        bowling_table_frame,
        text=text,
        font=header_font,
        bg=CARD,
        fg=ACCENT,
        width=12
    ).grid(
        row=1,
        column=col,
        padx=10,
        pady=10
    )

bowling_rows = []


# Batter Card
striker_label = tk.Label(
    player_frame,
    text=f"{striker_name}*\n0 (0)\n4s:0 6s:0\nSR:0.00",
    font=("Segoe UI", 14, "bold"),
    bg=CARD,
    fg=TEXT,
    width=24,
    height=6,
    highlightbackground=SUCCESS,
    highlightthickness=2
)

striker_label.grid(row=0, column=0, padx=20)

non_striker_label = tk.Label(
    player_frame,
    text=f"{non_striker_name}\n0 (0)\n4s:0 6s:0\nSR:0.00",
    font=("Segoe UI", 14, "bold"),
    bg=CARD,
    fg=TEXT,
    width=24,
    height=6,
    highlightbackground=ACCENT,
    highlightthickness=2
)

non_striker_label.grid(
    row=0,
    column=1,
    padx=20
)

bowler_label = tk.Label(
    player_frame,
    text=f"{current_bowler}\n0.0 - 0 - 0\nEco:0.00",
    font=("Segoe UI", 14, "bold"),
    bg=CARD,
    fg=TEXT,
    width=24,
    height=6,
    highlightbackground=WARNING,
    highlightthickness=2
)

bowler_label.grid(row=0, column=2, padx=20)

update_batters()
update_bowler()
update_bowling_table()
update_batting_table()
update_fow()
update_partnership()
update_full_batting_scorecard()


def show_match_summary():

    if not first_innings_summary:

        messagebox.showinfo(
            "Match Summary",
            "First innings not completed yet."
        )
        return

    summary_window = tk.Toplevel(root)

    summary_window.title("Match Summary")

    summary_window.geometry("900x700")

    summary_window.configure(bg=BACKGROUND)

    summary_text = tk.Text(
        summary_window,
        font=("Consolas",12),
        bg=CARD,
        fg=TEXT,
        wrap="word"
    )

    summary_text.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    summary = ""

    summary += "🏏 FIRST INNINGS SUMMARY\n"
    summary += "=" * 50 + "\n\n"

    summary += (
        f"{first_innings_summary['team']} "
        f"{first_innings_summary['runs']}/"
        f"{first_innings_summary['wickets']}\n"
    )

    summary += (
        f"Overs : "
        f"{first_innings_summary['overs']}\n\n"
    )

    summary += "BATTING SCORECARD\n"
    summary += "-" * 50 + "\n"

    for batter in first_innings_summary["batting"]:

        summary += (
            f"{batter['name']:<20}"
            f"{batter['runs']:>3}"
            f" ({batter['balls']})\n"
        )

    summary += "\n"

    summary += "FALL OF WICKETS\n"
    summary += "-" * 50 + "\n"

    for wicket in first_innings_summary["fow"]:

        summary += wicket + "\n"

    summary += "\n"

    extras = first_innings_summary["extras"]

    total_extras = (
        extras["wd"] +
        extras["nb"] +
        extras["bye"] +
        extras["lb"]
    )

    summary += (
        f"TOTAL EXTRAS : "
        f"{total_extras}\n\n"
    )

    summary += (
        f"Wides     : {extras['wd']}\n"
    )

    summary += (
        f"No Balls  : {extras['nb']}\n"
    )

    summary += (
        f"Byes      : {extras['bye']}\n"
    )

    summary += (
        f"Leg Byes  : {extras['lb']}\n"
    )
    summary += "\n\nBOWLING\n"
    summary += "-" * 50 + "\n"

    for bowler, stats in first_innings_summary["bowling"].items():

        overs = (
            f"{stats['balls']//6}."
            f"{stats['balls']%6}"
        )

        summary += (
            f"{bowler:<20}"
            f"{overs:<8}"
            f"{stats['runs']:<8}"
            f"{stats['wickets']}\n"
        )

    summary_text.insert(
        "1.0",
        summary
    )

    summary_text.config(
        state="disabled"
    )
    
summary_btn = tk.Button(
    scrollable_frame,
    text="📊 MATCH SUMMARY",
    font=("Segoe UI",14,"bold"),
    bg="#2563EB",
    fg="white",
    width=20,
    height=2,
    command=show_match_summary
)

summary_btn.pack(pady=20)
    
root.mainloop()