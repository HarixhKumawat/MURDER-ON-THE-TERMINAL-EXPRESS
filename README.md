# 🕵️‍♂️ MURDER ON THE TERMINAL EXPRESS 🚂

> *“TONIGHT ON THE TERMINAL EXPRESS... THREE CODER FRIENDS ENJOY A SMOOTH RELEASE. BUT BEFORE THE TRAIN REACHES THE STATION, A DREADED CORE DUMP OCCURS...”*

Welcome to **Murder on the Terminal Express**, a premium, retro-animated cyberpunk CLI murder mystery experience running entirely within your terminal window! 

Written in pure Python, this cinematic game uses a custom **Virtual Terminal Buffer Engine** to render fluid ASCII-art animations, scrolling parallax landscapes, character closeups, flickering blackouts, and dramatic interrogation scenes with **zero screen flickering**.

---

## 🎭 The Cast & Suspects

*   **Detective Prompt** (Yourself): A hard-boiled debugger who traces stack dumps, resolves pointer issues, and hunts down illegal instructions.
*   **Dash** (The Victim 💀): The old-school systems engineer. He compiled pristine kernel modules, insisted on standard libraries, and despised dependency bloat.
*   **Byte** (The Frontend Wizard): A designer who lives in HSL color spaces, responsive padding, and rounded borders. Under interrogation, she swears her latest PR only added modern transitions.
*   **Pip** (The NPM Addict 📦): A modern package engineer whose `node_modules` folder literally spans 1.2 Terabytes. He is notoriously sensitive when someone attempts to deprecate his favorite third-party dependencies...

---

## 🛠️ How It Works (Under the Hood)

Unlike typical terminal scripts that spam `print()` or call `clear` (which causes heavy flickering), **Murder on the Terminal Express** runs a custom **Double-Buffered Virtual Screen Engine**:
1.  **Grid Buffer**: It keeps a $24 \times 80$ matrix of characters and ANSI color tokens in memory.
2.  **Draw Operations**: All sprites, boxes, and texts are painted directly onto the virtual matrix off-screen.
3.  **Single-Write Flush**: The entire frame is compiled into a single unified stream of ANSI characters and flushed via `sys.stdout.write` at once, moving the cursor to `(0,0)` dynamically. This ensures beautiful, stutter-free animations.

---

## 🖥️ System Requirements

*   **Python**: Python 3.6 or newer.
*   **Terminal**: A modern terminal emulator with full ANSI escape color support:
    *   **macOS**: Terminal.app, iTerm2, or VS Code Integrated Terminal.
    *   **Linux**: GNOME Terminal, Alacritty, Konsole, etc.
    *   **Windows**: Windows Terminal (recommended), Git Bash, or VS Code Terminal.
*   **Screen Size**: Your terminal window must be at least **80 columns wide** and **24 rows high** (standard 80x24) to avoid ASCII art distortion or line-wrapping.

---

## 🚀 How to Run

Follow these simple steps to launch the cinematic mystery game:

### 1. Clone & Navigate to the Project
Clone the repository and navigate into the project directory:
```bash
git clone https://github.com/HarixhKumawat/MURDER-ON-THE-TERMINAL-EXPRESS.git
cd MURDER-ON-THE-TERMINAL-EXPRESS
```

### 2. Run the Script
Execute the Python script using Python 3:

*   **macOS / Linux**:
    ```bash
    python3 "MURDER ON THE TERMINAL EXPRESS.py"
    ```
*   **Windows**:
    ```cmd
    python "MURDER ON THE TERMINAL EXPRESS.py"
    ```

*(Optional for macOS/Linux)* - You can make the script executable directly:
```bash
chmod +x "MURDER ON THE TERMINAL EXPRESS.py"
./"MURDER ON THE TERMINAL EXPRESS.py"
```

### 3. Play!
*   Once the gorgeous purple Title Card renders, press **`ENTER`** to start the cinematic.
*   Sit back and watch the mystery unfold.
*   To force quit the cinematic at any point, press **`Ctrl + C`**.

---

## 📂 Project Structure

```
MURDER ON THE TERMINAL EXPRESS/
├── README.md                              <- This guide
└── MURDER ON THE TERMINAL EXPRESS.py     <- Main Python game script & animations
```

---

> [!NOTE]
> All characters and developer stereotypes in this terminal production are purely fictional. No `node_modules` folders were bloated or harmed in the making of this game.
