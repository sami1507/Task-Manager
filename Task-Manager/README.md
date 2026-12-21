# 🎯 TaskMaster Pro - Premium Task Manager

## Local recovery and verification

Use a writable working directory with a dedicated `data` folder. Keep a separate backup of both JSON files before updating. Run `python -m unittest discover -v` and `python main.py` with the pinned dependencies installed. Create a task in a temporary working directory, close, reopen and confirm the title and completion state.

An optional completion_credited flag records the first completion. Old tasks with a completion timestamp count as already credited. The statistics format is unchanged. The app locks its data directory while running. Each save first writes a checksummed pair to `data/pending-save.json`, then replaces both files and removes that temporary record. A failed replacement leaves the pair available for recovery. Free disk space or restore write access and retry. On restart the app finishes a pending save before opening either file. Keep the whole folder together. Do not mix versions from different backups. Use this version to finish any pending save before a downgrade. If startup reports an unreadable file, preserve the damaged folder and restore a known-good pair from the same backup into a fresh working directory. Verify the result there before resuming. For a rollback, restore the previous code against verified copies. Earlier versions can overwrite malformed files during autosave. No external credentials are required.

A **beautiful, feature-rich task management application** built with Python and PyQt6. TaskMaster Pro combines stunning UI/UX with powerful productivity features including gamification, Pomodoro timer, and advanced analytics.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![PyQt6](https://img.shields.io/badge/PyQt6-6.6.1-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## ✨ Key Features

### 🎨 **Premium UI/UX**
- **5 Beautiful Themes**: Dark, Light, Ocean, Sunset, Forest
- **Gradient Backgrounds**: Stunning color transitions
- **Glass Morphism Effects**: Modern frosted glass design
- **Smooth Animations**: Polished user experience
- **Responsive Design**: Works on all screen sizes

### 📋 **Task Management**
- **Complete CRUD Operations**: Create, Read, Update, Delete tasks
- **4 Priority Levels**: Urgent, High, Medium, Low
- **8 Categories**: Work, Personal, Shopping, Health, Learning, Finance, Home, Other
- **4 Status Types**: To Do, In Progress, Completed, Archived
- **Rich Task Details**: Title, description, due date, tags, estimated time
- **Smart Filtering**: Filter by status with one click
- **Auto-Save**: Recover interrupted file replacements

### 🍅 **Pomodoro Timer**
- **Focus Sessions**: 25-minute work intervals
- **Smart Breaks**: 5-minute short breaks, 15-minute long breaks
- **Task Integration**: Link pomodoros to specific tasks
- **Session Tracking**: Count completed focus sessions
- **Visual Progress**: Beautiful progress bar and timer display

### 🏆 **Gamification System**
- **Level System**: Earn XP and level up (Level 1-100+)
- **12+ Achievements**: Unlock badges for milestones
- **Streak Tracking**: Build daily completion streaks
- **Productivity Score**: 0-100 score based on activity
- **XP Rewards**: 
  - Create task: +5 XP
  - Complete task for the first time: +10 XP
  - Complete pomodoro: +15 XP
  - Unlock achievement: +50 XP

### 📊 **Analytics Dashboard**
- **Comprehensive Stats**: Tasks created, completed, completion rate
- **Visual Charts**: Progress bars and stat cards
- **Achievement Gallery**: View all unlocked badges
- **Task Breakdown**: Priority and category distribution
- **Streak Monitoring**: Current and longest streaks

### 💾 **Data Management**
- **JSON Storage**: Lightweight local data persistence
- **CSV Export**: Export tasks to spreadsheet
- **Auto-Save**: Saves every 30 seconds
- **Data Backup**: Easy to backup and restore

---

## 🚀 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download
```bash
cd windsurf-project-9
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python main.py
```

---

## 📖 User Guide

### Creating Your First Task

1. **Click "➕ New Task"** button
2. **Fill in task details**:
   - Title (required)
   - Description (optional)
   - Priority (Urgent/High/Medium/Low)
   - Category (Work/Personal/etc.)
   - Due Date
   - Estimated Time
   - Tags
3. **Click "💾 Save Task"**

### Using the Pomodoro Timer

1. **Go to "🍅 Focus" tab**
2. **Select a task** from dropdown (optional)
3. **Click "▶️ Start"** to begin 25-minute focus session
4. **Work until timer completes**
5. **Take a 5-minute break**
6. **Repeat!** Every 4 sessions = 15-minute long break

### Viewing Analytics

1. **Go to "📊 Analytics" tab**
2. **Check your level and XP progress**
3. **View productivity score** (0-100)
4. **See achievement badges** (locked/unlocked)
5. **Analyze task breakdown** by priority

### Changing Themes

1. **Click "🎨 Theme" button** in header
2. **Select your favorite theme**:
   - 🌙 Dark (default)
   - ☀️ Light
   - 🌊 Ocean
   - 🌅 Sunset
   - 🌲 Forest

### Exporting Tasks

1. **Click "📤 Export" button**
2. **Choose save location**
3. **Tasks exported to CSV** (open in Excel/Google Sheets)

---

## 🎮 Gamification Details

### Level System
- **XP Formula**: Level × 100 XP needed to level up
- **Example**: Level 5 → Level 6 requires 500 XP
- **Max Level**: No limit! Keep growing

### Achievements

| Achievement | Requirement | Icon |
|------------|-------------|------|
| First Steps | Complete 1 task | 🎯 |
| Getting Started | Complete 10 tasks | ⭐ |
| Task Master | Complete 50 tasks | 🏆 |
| Century | Complete 100 tasks | 💯 |
| Legend | Complete 500 tasks | 👑 |
| Week Warrior | 7-day streak | 🔥 |
| Monthly Master | 30-day streak | 📅 |
| Focus Beginner | 10 pomodoros | 🍅 |
| Focus Master | 100 pomodoros | 🎯 |
| Early Bird | Complete task before 8 AM | 🌅 |
| Night Owl | Complete task after 10 PM | 🦉 |
| Speedster | Complete 10 tasks in one day | ⚡ |

### Productivity Score Calculation
- **Tasks Completed**: Up to 40 points (2 points per task)
- **Current Streak**: Up to 30 points (5 points per day)
- **Pomodoros**: Up to 20 points (1 point per pomodoro)
- **Achievements**: Up to 10 points (2 points per badge)
- **Total**: 0-100 score

---

## 🎨 Theme Showcase

### 🌙 Dark Theme (Default)
- Deep purple gradient background
- Pink-to-red gradient buttons
- Perfect for night work

### ☀️ Light Theme
- Clean white background
- Blue-to-purple gradients
- Easy on the eyes

### 🌊 Ocean Theme
- Deep blue oceanic vibes
- Cyan accent colors
- Calm and focused

### 🌅 Sunset Theme
- Warm orange-red gradients
- Evening atmosphere
- Creative and energizing

### 🌲 Forest Theme
- Green nature tones
- Teal accents
- Refreshing and natural

---

## 📁 Project Structure

```
windsurf-project-9/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── models/
│   ├── __init__.py
│   ├── task.py            # Task data model
│   └── user_stats.py      # Statistics & gamification
├── utils/
│   ├── __init__.py
│   ├── theme_manager.py   # Theme system
│   ├── data_manager.py    # Data persistence
│   └── pomodoro_timer.py  # Pomodoro logic
├── ui/
│   ├── __init__.py
│   ├── main_window.py     # Main application window
│   ├── task_dialog.py     # Task create/edit dialog
│   ├── task_item_widget.py # Task list item
│   ├── pomodoro_widget.py # Pomodoro timer UI
│   └── stats_widget.py    # Analytics dashboard
└── data/
    ├── tasks.json         # Task storage (auto-created)
    └── stats.json         # Statistics storage (auto-created)
```

---

## 🔧 Technical Details

### Built With
- **PyQt6**: Modern Qt6 bindings for Python
- **Python 3.8+**: Core programming language
- **JSON**: Lightweight data storage

### Architecture
- **MVC Pattern**: Clean separation of concerns
- **Signal/Slot System**: Event-driven architecture
- **Dataclasses**: Type-safe data models
- **Enums**: Type-safe constants

### Performance
- **Auto-save**: Every 30 seconds
- **Lazy Loading**: Efficient memory usage
- **Smooth Animations**: 60 FPS rendering
- **Responsive UI**: No blocking operations

---

## 🎯 What Makes TaskMaster Pro Special?

### 1. **Beautiful Design**
Unlike basic task managers, TaskMaster Pro features:
- Premium gradient themes
- Glass morphism effects
- Smooth animations
- Professional typography

### 2. **Gamification**
Stay motivated with:
- XP and leveling system
- Achievement badges
- Streak tracking
- Productivity scoring

### 3. **Pomodoro Integration**
Built-in focus timer:
- Linked to tasks
- Automatic breaks
- Session counting
- Visual progress

### 4. **Comprehensive Analytics**
Track your productivity:
- Completion rates
- Priority breakdown
- Time tracking
- Visual charts

### 5. **Zero Setup**
Just run and go:
- No database required
- No configuration files
- Auto-creates data folder
- Works offline

---

## 💡 Tips & Tricks

### Boost Your Productivity
1. **Use Pomodoro Timer**: Focus in 25-minute bursts
2. **Set Priorities**: Tackle urgent tasks first
3. **Build Streaks**: Complete at least one task daily
4. **Use Categories**: Organize by life areas
5. **Add Tags**: Quick filtering and search

### Maximize XP Gains
1. **Complete Tasks**: +10 XP for each first completion
2. **Use Pomodoro**: +15 XP per session
3. **Build Streaks**: Unlock streak achievements
4. **Unlock Achievements**: +50 XP bonus
5. **Create Tasks**: +5 XP (plan ahead!)

### Keyboard Shortcuts
- **Ctrl+N**: New task (coming soon)
- **Ctrl+S**: Save (auto-saves already)
- **Ctrl+E**: Export tasks (coming soon)

---

## 🐛 Troubleshooting

### Application won't start
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Data not saving
- Check `data/` folder exists
- Ensure write permissions
- Look for error messages in console

### Theme not changing
- Restart application
- Check theme manager initialization

---

## 🚀 Future Enhancements

### Planned Features
- [ ] Cloud sync (Google Drive/Dropbox)
- [ ] Mobile companion app
- [ ] Team collaboration
- [ ] Calendar integration
- [ ] Voice commands
- [ ] Dark mode auto-switch
- [ ] Custom themes
- [ ] Task templates
- [ ] Recurring tasks
- [ ] Subtasks support
- [ ] File attachments
- [ ] Email notifications
- [ ] Desktop notifications
- [ ] Keyboard shortcuts
- [ ] Search functionality

---

## 👨‍💻 Author

**Sami** ([@sami1507](https://github.com/sami1507))

TaskMaster Pro is designed and developed by Sami with a focus on creating a beautiful, functional, and user-friendly productivity tool.

---

## 📄 License

MIT License - Feel free to use, modify, and distribute!

See the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **PyQt6**: Amazing Python GUI framework
- **Qt**: Powerful cross-platform toolkit
- **Python Community**: Endless inspiration

---

## 📞 Support

Having issues or suggestions?
- Check the troubleshooting section
- Review the user guide
- Open an issue on GitHub
- Check the documentation files

---

## 🌟 Show Your Support

If you find TaskMaster Pro useful:
- ⭐ Star this project
- 🐛 Report bugs
- 💡 Suggest features
- 🔧 Contribute code
- 📢 Share with others

---

**© 2026 Sami. All rights reserved.**

*Stay productive, stay focused, stay awesome!* 🚀
