#!/usr/bin/env python3
import time
import sys
import os

# ANSI escape codes
HIDE_CURSOR = '\033[?25l'
SHOW_CURSOR = '\033[?25h'
CLEAR_SCREEN = '\033[2J\033[H'

# Color Tokens
BLACK = '\033[30m'
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
MAGENTA = '\033[35m'
CYAN = '\033[36m'
WHITE = '\033[37m'

BRIGHT_BLACK = '\033[90m'
BRIGHT_RED = '\033[91m'
BRIGHT_GREEN = '\033[92m'
BRIGHT_YELLOW = '\033[93m'
BRIGHT_BLUE = '\033[94m'
BRIGHT_MAGENTA = '\033[95m'
BRIGHT_CYAN = '\033[96m'
BRIGHT_WHITE = '\033[97m'

RESET = '\033[0m'
BOLD = '\033[1m'
UNDERLINE = '\033[4m'

# Map GRAY alias for retro-compatibility
GRAY = BRIGHT_BLACK

# ==========================================
# ASCII ART ASSETS (With doubled backslashes)
# ==========================================

TITLE_CARD = [
    " __  __ _    _ _____  _____  ______ _____  ",
    "|  \\\\/  | |  | |  __ \\\\|  __ \\\\|  ____|  __ \\\\ ",
    "| \\\\  / | |  | | |__) | |  | | |__  | |__) |",
    "| |\\\\/| | |  | |  _  /| |  | |  __| |  _  / ",
    "| |  | | |__| | | \\\\ \\\\| |__| | |____| | \\\\ \\\\ ",
    "|_|  |_|\\\\____/|_|  \\\\_\\\\_____/|______|_|  \\\\_\\\\",
]

# Landscape background
stars = "    *        .             +         .          *        .             +        "
mountains = [
    "             /\\\\                                               /\\\\             ",
    "            /  \\\\       /\\\\                                    /  \\\\       /\\\\   ",
    "           /    \\\\     /  \\\\        /\\\\                        /    \\\\     /  \\\\  ",
    "          /      \\\\   /    \\\\      /  \\\\                      /      \\\\   /    \\\\ ",
    "         /________\\\\_/______\\\\____/____\\\\____________________/________\\\\_/______\\\\"
]

# Train assets
train_sprite = [
    "      _  ___________________________________________  _   ",
    "    _|_|| [B] [P] [D]  .---.  .---.  .---.  .---.   ||_|_ ",
    "   [   ||  o   o   o   |   |  |   |  |   |  |   |   ||   ]",
    "  /____||______________|___|__|___|__|___|__|___|_ _||____\\",
]

wheel_frames = [
    "  oo-oo  O=O=======O=O  O=O=======O=O  O=O=======O=O  oo-oo",
    "  oo-oo  O-O=======O-O  O-O=======O-O  O-O=======O-O  oo-oo",
    "  oo-oo  O/O=======O/O  O/O=======O/O  O/O=======O/O  oo-oo",
    "  oo-oo  O|O=======O|O  O|O=======O|O  O|O=======O|O  oo-oo"
]

tracks_base = "== == == == == == == == == == == == == == == == == == == == == == == == == == =="

# Character Lounge Sprites
byte_lounge = [
    "   [o_o]  ",
    "   \\\\ - /  ",
    "   /   \\\\  ",
    "  /|   |\\\\ ",
    "   |___|  ",
    "  /     \\\\ "
]

pip_lounge = [
    "   \\\\_o_/  ",
    "   (>_<)  ",
    "   /   \\\\  ",
    "  /|   |\\\\ ",
    "   |___|  ",
    "  /     \\\\ "
]

dash_lounge = [
    "   .---.  ",
    "  (|-_-|) ",
    "   /   \\\\  ",
    "  /|   |\\\\ ",
    "   |___|  ",
    "  /     \\\\ "
]

dash_slumped = [
    "    x_x   ",
    "  ((___)) ",
    "  //   \\\\\\\\ ",
    " //_____\\\\\\\\",
    " [=======]",
    " /       \\\\"
]

# Character Close-up Portraits
byte_portrait = [
    "      .---------.      ",
    "     /   _   _   \\\\     ",
    "    |   [o]-[o]   |    ",
    "    |     _|_     |    ",
    "    |    \\\\___/    |    ",
    "     \\\\           /     ",
    "      '---------'      ",
    "       /   |   \\\\       ",
    "      /    |    \\\\      "
]

pip_portrait = [
    "      .---------.      ",
    "     /   _   _   \\\\     ",
    "    |   (>   <)   |    ",
    "    |     _|_     |    ",
    "    |    /~~\\\\     |    ",
    "     \\\\  |  o |   /     ",
    "      '---------'      ",
    "       /   |   \\\\       ",
    "      /    |    \\\\      "
]

detective_portrait = [
    "     ____________      ",
    "    /____________\\\\     ",
    "      .---------.      ",
    "     /  [O]  [o] \\\\     ",
    "    |      ||     |    ",
    "    |    \\\\___/    |    ",
    "     \\\\           /     ",
    "      '---------'      ",
    "       /   |   \\\\       "
]

# Running Sprites
pip_run_1 = [
    "   \\\\_o_/  ",
    "   (>_<)  ",
    "   /   \\\\  ",
    "  /|   |\\\\ ",
    "   / \\\\    ",
    "  /   \\\\   "
]

pip_run_2 = [
    "   \\\\_o_/  ",
    "   (>_<)  ",
    "   /   \\\\  ",
    "  /|   |\\\\ ",
    "    / \\\\   ",
    "   /   \\\\  "
]

det_run_1 = [
    "  ____________ ",
    " /____________\\ ",
    "   .---------. ",
    "  /  [O]  [o] \\ ",
    " |      ||     |",
    "  \\\\    \\\\_/    /",
    "   '---------' ",
    "    /   |   \\\\  ",
    "   / \\\\  |      "
]

det_run_2 = [
    "  ____________ ",
    " /____________\\ ",
    "   .---------. ",
    "  /  [O]  [o] \\ ",
    " |      ||     |",
    "  \\\\    \\\\_/    /",
    "   '---------' ",
    "    /   |   \\\\  ",
    "        |  / \\\\ "
]

table = [
    "  ======================================  ",
    "  \\\\   [Tea]    [Kernel.c]   [NPM-Install]/",
    "   \\\\____________________________________/ "
]

# ==========================================
# VIRTUAL TERMINAL BUFFER ENGINE
# ==========================================

class Terminal:
    def __init__(self, height=24, width=80):
        self.height = height
        self.width = width
        self.clear()
        
    def clear(self):
        self.buffer = [[" " for _ in range(self.width)] for _ in range(self.height)]
        self.colors = [[RESET for _ in range(self.width)] for _ in range(self.height)]
        
    def put_str(self, row, col, string, color=RESET):
        if row < 0 or row >= self.height:
            return
        for i, char in enumerate(string):
            c_col = col + i
            if c_col < 0 or c_col >= self.width:
                continue
            self.buffer[row][c_col] = char
            self.colors[row][c_col] = color
            
    def put_sprite(self, row, col, sprite_lines, color=RESET):
        for r_idx, line in enumerate(sprite_lines):
            self.put_str(row + r_idx, col, line, color)
            
    def draw_box(self, r1, c1, r2, c2, border_color=RESET):
        self.put_str(r1, c1, "┌", border_color)
        self.put_str(r1, c2, "┐", border_color)
        self.put_str(r2, c1, "└", border_color)
        self.put_str(r2, c2, "┘", border_color)
        for col in range(c1 + 1, c2):
            self.put_str(r1, col, "─", border_color)
            self.put_str(r2, col, "─", border_color)
        for row in range(r1 + 1, r2):
            self.put_str(row, c1, "│", border_color)
            self.put_str(row, c2, "│", border_color)
            
    def render(self):
        frame_parts = []
        for r in range(self.height):
            current_color = None
            row_str = []
            for c in range(self.width):
                cell_color = self.colors[r][c]
                cell_char = self.buffer[r][c]
                if cell_color != current_color:
                    row_str.append(cell_color)
                    current_color = cell_color
                row_str.append(cell_char)
            row_str.append(RESET)
            frame_parts.append("".join(row_str))
        
        # Cursor home & write single large frame block to completely eliminate flickering
        sys.stdout.write("\033[H" + "\n".join(frame_parts))
        sys.stdout.flush()

# ==========================================
# DIALOGUE & CINEMATIC SUBSYS
# ==========================================

def beep():
    sys.stdout.write('\a')
    sys.stdout.flush()

def display_dialogue(term, speaker, text, color=BRIGHT_WHITE, delay=0.02, wait=1.5, draw_callback=None):
    tick = 0
    # Words parsing and lines layout
    for limit in range(1, len(text) + 1):
        if draw_callback:
            draw_callback(term, tick)
        else:
            term.clear()
            
        term.draw_box(17, 2, 23, 77, border_color=BRIGHT_CYAN)
        term.put_str(17, 5, f" {speaker} ", BOLD + BRIGHT_YELLOW)
        
        visible_text = text[:limit]
        words = visible_text.split(" ")
        lines = []
        current_line = ""
        for word in words:
            if len(current_line) + len(word) + 1 > 70:
                lines.append(current_line)
                current_line = word
            else:
                if current_line:
                    current_line += " " + word
                else:
                    current_line = word
        if current_line:
            lines.append(current_line)
            
        for idx, line in enumerate(lines[:5]):
            term.put_str(18 + idx, 4, line, color)
            
        term.render()
        tick += 1
        time.sleep(delay)
        
    time.sleep(wait)

# ==========================================
# CINEMATIC SCENE HANDLERS
# ==========================================

def draw_parallax_express(term, step):
    term.clear()
    term.draw_box(0, 0, 23, 79, border_color=BRIGHT_MAGENTA)
    
    # Parallax Background Stars (Slow)
    star_shift = step // 4
    for r in range(1, 5):
        for c in range(1, 79):
            idx = (c + star_shift) % len(stars)
            if stars[idx] != ' ':
                term.buffer[r][c] = stars[idx]
                term.colors[r][c] = BRIGHT_WHITE
                
    # Mountains (Medium)
    mtn_shift = step // 2
    for r in range(5, 10):
        for c in range(1, 79):
            mtn_row = r - 5
            idx = (c + mtn_shift) % len(mountains[0])
            char = mountains[mtn_row][idx]
            if char != ' ':
                term.buffer[r][c] = char
                term.colors[r][c] = BRIGHT_BLACK

    # Tracks & Ground (Fast)
    track_shift = step
    track_line = tracks_base[track_shift % 3:] + tracks_base[:track_shift % 3]
    term.put_str(16, 1, track_line[:78], GRAY)
    term.put_str(17, 1, "||" * 39, GRAY)
    
    # Speeding train
    term.put_sprite(11, 10, train_sprite, color=BRIGHT_CYAN)
    term.put_str(15, 10, wheel_frames[step % len(wheel_frames)], color=WHITE)

def play_act1_express(term):
    for step in range(50):
        draw_parallax_express(term, step)
        if step == 10:
            term.put_str(8, 25, "TONIGHT ON THE TERMINAL EXPRESS...", BOLD + BRIGHT_YELLOW)
        elif step > 10 and step < 30:
            term.put_str(8, 25, "TONIGHT ON THE TERMINAL EXPRESS...", BOLD + BRIGHT_YELLOW)
        elif step >= 30:
            term.put_str(8, 20, "THREE CODER FRIENDS ENJOY A SMOOTH RELEASE.", BOLD + BRIGHT_GREEN)
        term.render()
        time.sleep(0.08)

def draw_lounge_scene(term, landscape_offset, dash_dead=False, sound_alarm=False):
    term.clear()
    # Carriage wall border
    term.draw_box(0, 0, 16, 79, border_color=BRIGHT_BLACK if not sound_alarm else RED)
    term.put_str(0, 20, " THE TERMINAL EXPRESS - LOUNGE CAR ", BOLD + (BRIGHT_CYAN if not sound_alarm else BRIGHT_RED))
    
    # Draw scrolling window landscape
    window_border_color = BRIGHT_BLUE if not sound_alarm else RED
    term.draw_box(1, 8, 8, 71, border_color=window_border_color)
    for r in range(2, 8):
        for c in range(9, 71):
            if sound_alarm:
                if (c + landscape_offset) % 10 < 5:
                    term.buffer[r][c] = "!"
                    term.colors[r][c] = RED
                else:
                    term.buffer[r][c] = " "
                    term.colors[r][c] = RESET
                continue
                
            # Star scroll (slower)
            if r in [2, 3]:
                idx = (c + landscape_offset // 2) % len(stars)
                term.buffer[r][c] = stars[idx]
                term.colors[r][c] = BRIGHT_WHITE
            # Mountain scroll
            else:
                mtn_row = r - 4
                idx = (c + landscape_offset) % len(mountains[0])
                char = mountains[mtn_row][idx]
                if char != ' ':
                    term.buffer[r][c] = char
                    term.colors[r][c] = BRIGHT_BLACK
                else:
                    term.buffer[r][c] = ' '
                    term.colors[r][c] = RESET

    # Characters sitting
    # Byte on the left
    term.put_sprite(9, 6, byte_lounge, color=BRIGHT_GREEN)
    term.put_str(8, 9, "Byte", BOLD + GREEN)
    
    # Dash in the middle (either alive or dead/slumped)
    if dash_dead:
        term.put_sprite(10, 35, dash_slumped, color=BRIGHT_RED if sound_alarm else GRAY)
        term.put_str(8, 38, "Dash [RIP]", BOLD + RED)
    else:
        term.put_sprite(9, 35, dash_lounge, color=BRIGHT_CYAN)
        term.put_str(8, 38, "Dash", BOLD + CYAN)
        
    # Pip on the right
    term.put_sprite(9, 64, pip_lounge, color=BRIGHT_YELLOW)
    term.put_str(8, 67, "Pip", BOLD + YELLOW)

    # Table layered on top of character bodies
    term.put_sprite(13, 20, table, color=BRIGHT_WHITE if not sound_alarm else RED)
    
    if dash_dead:
        term.put_str(14, 34, "💀 CORE DUMP 💀", BOLD + RED)

def play_act2_lounge(term):
    # Setup lounge scrolling callback
    lounge_tick = [0] # wrapper for mutability
    def lounge_bg(t, tick_cnt):
        lounge_tick[0] += 1
        draw_lounge_scene(t, lounge_tick[0], dash_dead=False)

    display_dialogue(term, "Pip", "I can't believe we actually did it! We launched version 1.0.0, and there wasn't a single compiler warning!", BRIGHT_YELLOW, draw_callback=lounge_bg)
    display_dialogue(term, "Byte", "Yes! It is a complete masterpiece. All my CSS styling is fully responsive and pristine.", BRIGHT_GREEN, draw_callback=lounge_bg)
    display_dialogue(term, "Dash", "Hmph. The core kernel assembly module is solid. But the package dependencies... bloated.", BRIGHT_CYAN, draw_callback=lounge_bg)
    display_dialogue(term, "Pip", "Bloated? Hey! My npm install added 14,000 helper modules! That makes it modern!", BRIGHT_YELLOW, draw_callback=lounge_bg)

def play_act3_blackout(term):
    # Flicker lights out
    for f in range(12):
        term.clear()
        if f % 2 == 0:
            term.draw_box(0, 0, 23, 79, border_color=GRAY)
            term.put_str(11, 20, "!!! CAUTION: SEGMENTATION FAULT TUNNEL AHEAD !!!", BOLD + RED)
        term.render()
        time.sleep(0.15)
        
    # Enter pitch black tunnel
    beep()
    term.clear()
    term.draw_box(0, 0, 23, 79, border_color=BRIGHT_BLACK)
    term.put_str(8, 30, "* RUMBLE * RUMBLE *", BOLD + GRAY)
    term.render()
    time.sleep(1.0)
    
    # The Scream!
    beep()
    term.clear()
    term.draw_box(0, 0, 23, 79, border_color=RED)
    term.put_str(6, 15, "   SSSSS    CCCC   RRRRR   EEEEE   AAAA   M   M  !! ", BOLD + BRIGHT_RED)
    term.put_str(7, 15, "  S        C       R    R  E      A    A  MM MM  !! ", BOLD + BRIGHT_RED)
    term.put_str(8, 15, "   SSS     C       RRRRR   EEEE   AAAAAA  M M M  !! ", BOLD + BRIGHT_RED)
    term.put_str(9, 15, "      S    C       R  R    E      A    A  M   M     ", BOLD + BRIGHT_RED)
    term.put_str(10, 15, "  SSSS      CCCC   R   R   EEEEE  A    A  M   M  !! ", BOLD + BRIGHT_RED)
    term.put_str(13, 28, "A sharp gun-shot echo splits the night!", BOLD + WHITE)
    term.render()
    time.sleep(2.0)

def play_act4_discovery(term):
    # Lights flicker back on, flashing RED
    for i in range(10):
        draw_lounge_scene(term, i * 2, dash_dead=True, sound_alarm=(i % 2 == 0))
        term.render()
        time.sleep(0.12)
        
    lounge_tick = [0]
    def lounge_dead_bg(t, tick_cnt):
        lounge_tick[0] += 1
        draw_lounge_scene(t, lounge_tick[0], dash_dead=True, sound_alarm=True)
        
    display_dialogue(term, "Byte", "OH MY GOD! The system lights have turned red! What happened?!", BRIGHT_GREEN, draw_callback=lounge_dead_bg)
    display_dialogue(term, "Pip", "D-Dash?! Dash isn't responding! His heart process is core-dumped!", BRIGHT_YELLOW, draw_callback=lounge_dead_bg)
    display_dialogue(term, "Byte", "His CPU usage went to zero! He has been SIGKILLed! This is a core murder!", BRIGHT_GREEN, draw_callback=lounge_dead_bg)
    
    # Enter Detective
    def lounge_det_bg(t, tick_cnt):
        lounge_tick[0] += 1
        draw_lounge_scene(t, lounge_tick[0], dash_dead=True, sound_alarm=False)
        # Put detective sprite sliding from the left
        t.put_sprite(7, min(lounge_tick[0], 20), detective_portrait[2:], color=BRIGHT_WHITE)
        t.put_str(6, min(lounge_tick[0], 20) + 3, "Detective Prompt", BOLD + WHITE)
        
    display_dialogue(term, "Detective Prompt", "Stand back, citizens. I am Detective Prompt. I trace stack dumps and resolve pointer issues. We have a murderer among us.", BRIGHT_WHITE, draw_callback=lounge_det_bg)

def draw_interrogation(term, portrait, speaker_name, portrait_color=BRIGHT_WHITE, shake=False, sweat=False, tick=0):
    term.clear()
    term.draw_box(0, 0, 16, 79, border_color=BRIGHT_CYAN)
    term.put_str(0, 20, f" INTERROGATION: {speaker_name.upper()} ", BOLD + BRIGHT_YELLOW)
    
    col_offset = 0
    if shake:
        col_offset = 1 if tick % 2 == 0 else -1
        
    term.put_sprite(3, 8 + col_offset, portrait, color=portrait_color)
    
    if sweat:
        sweat_frame = tick % 8
        if sweat_frame < 6:
            term.put_str(3 + sweat_frame, 25 + col_offset, "💧", BRIGHT_BLUE)
            
    for row in range(1, 16):
        term.put_str(row, 34, "│", BRIGHT_BLACK)
        
    # Detective fedora placeholder on the right
    term.put_sprite(3, 48, detective_portrait, color=BRIGHT_WHITE)
    term.put_str(2, 50, "DETECTIVE PROMPT", BOLD + WHITE)

def play_act5_interrogation(term):
    # Interrogate Byte
    def byte_bg(t, tick):
        draw_interrogation(t, byte_portrait, "Byte", BRIGHT_GREEN, sweat=True, tick=tick)
        
    display_dialogue(term, "Detective Prompt", "Byte, you're the frontend specialist. You had access to the workspace. Did you format Dash's kernel directory?", BRIGHT_WHITE, draw_callback=byte_bg)
    display_dialogue(term, "Byte", "No! Never! I was only modifying the index.css transitions! Dash was a master coder, his designs were ugly but his code was fast!", BRIGHT_GREEN, draw_callback=byte_bg)
    display_dialogue(term, "Detective Prompt", "Your CSS transitions are notoriously slow, Byte. A perfect cover-up for a thread lock...", BRIGHT_WHITE, draw_callback=byte_bg)
    display_dialogue(term, "Byte", "I swear, my PR only added round corners! I didn't deprecate his files!", BRIGHT_GREEN, draw_callback=byte_bg)

    # Interrogate Pip
    def pip_bg(t, tick):
        draw_interrogation(t, pip_portrait, "Pip", BRIGHT_YELLOW, shake=True, tick=tick)
        
    display_dialogue(term, "Detective Prompt", "Pip. You love dependencies. Dash constantly complained that your node_modules directory was eating up the hard drive.", BRIGHT_WHITE, draw_callback=pip_bg)
    display_dialogue(term, "Pip", "D-Dash was old school! He believed in standard libraries! But I wouldn't kill him over that! I'm just a bubbly packager!", BRIGHT_YELLOW, draw_callback=pip_bg)
    display_dialogue(term, "Detective Prompt", "Is that so? Let's check the server logs.", BRIGHT_WHITE, draw_callback=pip_bg)

def play_act6_deduction(term):
    term.clear()
    term.draw_box(0, 0, 16, 79, border_color=BRIGHT_MAGENTA)
    term.put_str(0, 25, " THE DETECTIVE'S DEDUCTION ", BOLD + BRIGHT_CYAN)
    
    log_lines = [
        "23:40:02 [Dash] Completed kernel.c build.",
        "23:41:15 [System] Warning: node_modules size exceeds 1.2 Terabytes.",
        "23:41:50 [Dash] Merged PR #104: Deprecate npm-left-pad and replace with stdlib.",
        "23:41:59 [System] Alert: left-pad deprecated by Dash.",
        "23:42:00 [Pip] Git force-push signature matches key ID: Pip_Super_Dev_SSH.",
        "23:42:01 [System] FATAL: Dash terminated via SIGKILL."
    ]
    
    for idx, line in enumerate(log_lines):
        term.put_str(3 + idx, 5, line, BRIGHT_GREEN if "Warning" not in line and "Alert" not in line and "FATAL" not in line else BRIGHT_RED)
        term.render()
        time.sleep(0.6)
        
    display_dialogue(term, "Detective Prompt", "The evidence is absolute. Dash deprecated your favorite module: left-pad. And you, Pip, executed your ultimate revenge!", BRIGHT_WHITE)
    display_dialogue(term, "Pip", "No... that's impossible! How did you trace my SSH token?!", BRIGHT_YELLOW)
    display_dialogue(term, "Detective Prompt", "You forgot to clear your bash history, Pip! IT WAS YOU!", BRIGHT_WHITE)

def play_act7_chase(term):
    # Pip flees, Detective chases
    for i in range(40):
        term.clear()
        term.draw_box(0, 0, 16, 79, border_color=BRIGHT_BLACK)
        term.put_str(0, 30, " CORRIDOR CHASE ", BOLD + BRIGHT_RED)
        
        # Parallax moving pillars in train corridor
        pillar_x = (80 - i * 3) % 80
        for r in range(1, 16):
            term.put_str(r, pillar_x, "█", BRIGHT_BLACK)
            term.put_str(r, (pillar_x + 40) % 80, "█", BRIGHT_BLACK)
            
        pip_col = 30 + i
        pip_sprite = pip_run_1 if i % 2 == 0 else pip_run_2
        term.put_sprite(8, pip_col, pip_sprite, color=BRIGHT_YELLOW)
        term.put_str(7, pip_col + 3, "Pip", BOLD + YELLOW)
        
        det_col = 2 + i
        det_sprite = det_run_1 if i % 2 == 0 else det_run_2
        term.put_sprite(7, det_col, det_sprite, color=BRIGHT_WHITE)
        term.put_str(6, det_col + 3, "Detective", BOLD + WHITE)
        
        if i > 15:
            term.put_str(10, det_col + 15, "~~~ ( SIGKILL ) ~~~>", BOLD + BRIGHT_RED)
            
        term.render()
        time.sleep(0.08)

    # Arrest / Lockup scene
    beep()
    term.clear()
    term.draw_box(0, 0, 16, 79, border_color=BRIGHT_YELLOW)
    term.put_str(0, 30, " CAGE ENFORCE - SIGSTOP ", BOLD + BRIGHT_RED)
    
    # Draw bars in center
    term.draw_box(3, 25, 14, 55, border_color=BRIGHT_YELLOW)
    for col in range(28, 53, 4):
        for r in range(4, 14):
            term.put_str(r, col, "║", BRIGHT_YELLOW)
            
    # Pip trapped behind bars
    term.put_sprite(7, 34, pip_lounge, color=BRIGHT_YELLOW)
    term.put_str(6, 37, "Pip", BOLD + YELLOW)
    
    # Detective outside
    term.put_sprite(7, 8, detective_portrait[2:], color=BRIGHT_WHITE)
    term.put_str(6, 10, "Detective", BOLD + WHITE)
    term.render()
    
    display_dialogue(term, "Pip", "I would have gotten away with it too, if it weren't for your pesky compiler tracing static types!", BRIGHT_YELLOW)
    display_dialogue(term, "Detective Prompt", "Case closed. System restored.", BRIGHT_WHITE)

def play_act8_outro(term):
    credits = [
        "MURDER ON THE TERMINAL EXPRESS",
        "==============================",
        "",
        "A Terminal Production",
        "By Harixh & Google DeepMind",
        "",
        "--- CAST ---",
        "Detective Prompt ..... Yourself",
        "Dash (The Victim) .... Backend Engineer",
        "Byte ................. Frontend Wizard",
        "Pip (The Killer) ..... NPM Addict",
        "",
        "--- DESIGN SYSTEM ---",
        "ANSI Color Tokens",
        "Virtual Screen Double-Buffer Engine",
        "",
        "--- SPECIAL THANKS ---",
        "The Awesome User!",
        "",
        "==============================",
        "          THE END",
        "=============================="
    ]
    
    for step in range(len(credits) + 16):
        term.clear()
        term.draw_box(0, 0, 16, 79, border_color=BRIGHT_MAGENTA)
        term.put_str(0, 32, " CREDITS ", BOLD + BRIGHT_CYAN)
        
        for idx, line in enumerate(credits):
            row = 15 - step + idx
            if 1 <= row <= 15:
                col = (80 - len(line)) // 2
                term.put_str(row, col, line, BOLD + BRIGHT_WHITE if "===" in line or "THE END" in line else WHITE)
                
        term.render()
        time.sleep(0.12)

# ==========================================
# MAIN EXECUTION ROUTINE
# ==========================================

def play_title_screen(term):
    term.clear()
    term.draw_box(0, 0, 23, 79, border_color=BRIGHT_CYAN)
    
    # Put title logo
    term.put_sprite(4, 18, TITLE_CARD, color=BRIGHT_MAGENTA)
    term.put_str(11, 23, "--- ON THE TERMINAL EXPRESS ---", BOLD + BRIGHT_YELLOW)
    term.put_str(13, 27, "A Premium Cyberpunk Murder Mystery", WHITE)
    
    # Train outline at the bottom
    term.put_sprite(16, 10, train_sprite, color=GRAY)
    term.put_str(20, 10, wheel_frames[0], color=GRAY)
    
    term.put_str(22, 23, "[ Press ENTER to Play Cinematic ]", BOLD + BRIGHT_GREEN)
    term.render()

def main():
    try:
        sys.stdout.write(HIDE_CURSOR)
        sys.stdout.write(CLEAR_SCREEN)
        sys.stdout.flush()
        
        term = Terminal()
        play_title_screen(term)
        
        # Restore cursor temporarily for input then hide again
        sys.stdout.write(SHOW_CURSOR)
        sys.stdout.flush()
        input()
        sys.stdout.write(HIDE_CURSOR)
        sys.stdout.flush()
        
        # Play the acts
        play_act1_express(term)
        play_act2_lounge(term)
        play_act3_blackout(term)
        play_act4_discovery(term)
        play_act5_interrogation(term)
        play_act6_deduction(term)
        play_act7_chase(term)
        play_act8_outro(term)
        
    except KeyboardInterrupt:
        sys.stdout.write(CLEAR_SCREEN)
        print(f"\n{CYAN}Cinema stopped.{RESET}\n")
    finally:
        sys.stdout.write(SHOW_CURSOR)
        sys.stdout.write(CLEAR_SCREEN)
        sys.stdout.flush()

if __name__ == "__main__":
    main()
