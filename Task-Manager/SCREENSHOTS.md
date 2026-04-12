# 📸 TaskMaster Pro - Screenshot Guide

## 🎯 What You'll See When You Run The App

This guide shows you exactly what TaskMaster Pro looks like in action!

---

## 🚀 Application Launch

### First Launch
When you run `python main.py`, you'll see:

**Window Title**: TaskMaster Pro - Premium Task Manager
**Size**: 1200x800 pixels (resizable)
**Theme**: Dark theme by default (beautiful purple gradient)

---

## 📋 Main Window - Tasks Tab

### Header Section
```
┌────────────────────────────────────────────────────────────────┐
│  ✨ TaskMaster Pro              🎨 Theme    📤 Export           │
└────────────────────────────────────────────────────────────────┘
```
- **Left**: Large title with sparkle emoji
- **Right**: Theme selector and Export buttons

### Action Bar
```
┌────────────────────────────────────────────────────────────────┐
│  ➕ New Task   All   To Do   In Progress   Completed            │
└────────────────────────────────────────────────────────────────┘
```
- **New Task**: Pink gradient button (primary)
- **Filter Buttons**: Blue gradient buttons (secondary)

### Task List (Empty State)
When you first start, the list is empty with a clean gradient background.

### Task List (With Tasks)
Each task appears as a beautiful card:
```
┌────────────────────────────────────────────────────────────────┐
│ ☐ 🔴 Complete project presentation          💼 Work            │
│    Prepare slides and practice delivery                        │
│    ⏰ Dec 15, 2024 5:00 PM  🍅 2  #urgent #presentation        │
│                                              ✏️  🗑️            │
└────────────────────────────────────────────────────────────────┘
```

**Elements:**
- Checkbox (left)
- Priority dot (🔴🟠🟡🟢)
- Task title (bold)
- Category badge (right)
- Description (if any)
- Due date, pomodoro count, tags
- Edit and delete buttons

### Footer Stats
```
┌────────────────────────────────────────────────────────────────┐
│ ⭐ Level 1  ✨ 0 XP  🔥 0 day streak  📝 0 To Do  ✅ 0 Completed │
└────────────────────────────────────────────────────────────────┘
```

---

## 🍅 Pomodoro Tab

### Timer Display
```
                  🍅 Pomodoro Focus Timer
                  
                      Focus Time
                      
                        25:00
                        
        ████████████████████████████████████████  0%
        
        Working on: [Select a task...]
        
        ▶️ Start        🔄 Reset        ⏭️ Skip
        
        Sessions: 0                Task Pomodoros: 0
```

**Features:**
- Huge 72pt timer display
- Session type label
- Progress bar (gradient fill)
- Task selector dropdown
- Three control buttons
- Session statistics

### When Timer is Running
- Timer counts down: 24:59, 24:58, etc.
- Progress bar fills up
- Start button changes to "⏸️ Pause"
- Timer text turns pink/red

### During Break
- Timer shows 05:00 or 15:00
- Session type shows "Short Break" or "Long Break"
- Timer text turns blue
- Start button shows "▶️ Start Focus"

---

## 📊 Analytics Tab

### Level Section
```
┌────────────────────────────────────────────────────────────────┐
│                                                                 │
│                        ⭐ Level 1                               │
│                                                                 │
│                        0 / 100 XP                               │
│        ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  0%         │
│                                                                 │
│                  Productivity Score: 0/100                      │
│        ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  0%         │
│                                                                 │
└────────────────────────────────────────────────────────────────┘
```

### Stats Grid (6 Cards)
```
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│      📝      │  │      ✅      │  │      🍅      │
│      0       │  │      0       │  │      0       │
│   Created    │  │  Completed   │  │  Pomodoros   │
└──────────────┘  └──────────────┘  └──────────────┘

┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│      🔥      │  │      🏆      │  │      📊      │
│    0 days    │  │    0 days    │  │      0%      │
│   Streak     │  │   Longest    │  │     Rate     │
└──────────────┘  └──────────────┘  └──────────────┘
```

### Achievements Section
```
                    🏆 Achievements
                    
                    0/12 Unlocked
                    
┌────┐  ┌────┐  ┌────┐  ┌────┐  ┌────┐  ┌────┐
│🔒🎯│  │🔒⭐│  │🔒🏆│  │🔒💯│  │🔒👑│  │🔒🔥│
│Lock│  │Lock│  │Lock│  │Lock│  │Lock│  │Lock│
└────┘  └────┘  └────┘  └────┘  └────┘  └────┘
```

All achievements start locked (grayed out with 🔒)

---

## 🎨 Theme Selector

When you click "🎨 Theme", a menu appears:
```
┌─────────────────┐
│ 🌙 Dark         │ ← Currently selected
│ ☀️ Light        │
│ 🌊 Ocean        │
│ 🌅 Sunset       │
│ 🌲 Forest       │
└─────────────────┘
```

### Theme Previews

**🌙 Dark Theme**
- Background: Deep purple gradient
- Buttons: Pink to red gradient
- Cards: Semi-transparent white
- Text: White

**☀️ Light Theme**
- Background: Light blue-gray gradient
- Buttons: Blue to purple gradient
- Cards: White with subtle shadow
- Text: Dark gray

**🌊 Ocean Theme**
- Background: Deep blue gradient
- Buttons: Cyan to blue gradient
- Cards: Semi-transparent white
- Text: White

**🌅 Sunset Theme**
- Background: Purple to blue gradient
- Buttons: Orange to red gradient
- Cards: Semi-transparent white
- Text: White

**🌲 Forest Theme**
- Background: Dark green gradient
- Buttons: Emerald to teal gradient
- Cards: Semi-transparent white
- Text: White

---

## 📝 Task Dialog

When you click "➕ New Task", a dialog opens:

```
┌─────────────────────────────────────────────────────────┐
│  📝 Task Details                                         │
├─────────────────────────────────────────────────────────┤
│  Title:                                                  │
│  ┌─────────────────────────────────────────────────────┐│
│  │ [Enter task title...]                               ││
│  └─────────────────────────────────────────────────────┘│
│                                                          │
│  Description:                                            │
│  ┌─────────────────────────────────────────────────────┐│
│  │ [Enter task description...]                         ││
│  │                                                      ││
│  └─────────────────────────────────────────────────────┘│
│                                                          │
│  Priority:                Category:                      │
│  🟡 Medium                📌 Other                       │
│                                                          │
│  Status:                  Due Date:                      │
│  📋 To Do                 Apr 12, 2026 1:35 PM          │
│                                                          │
│  Estimated Time (minutes):                               │
│  [e.g., 30]                                             │
│                                                          │
│  Tags (comma-separated):                                 │
│  [e.g., urgent, important, work]                        │
│                                                          │
│                          Cancel    💾 Save Task          │
└─────────────────────────────────────────────────────────┘
```

**Dropdowns:**
- Priority: 🔴 Urgent, 🟠 High, 🟡 Medium, 🟢 Low
- Category: 💼 Work, 👤 Personal, 🛒 Shopping, 💪 Health, 📚 Learning, 💰 Finance, 🏠 Home, 📌 Other
- Status: 📋 To Do, ⚡ In Progress, ✅ Completed, 📦 Archived

---

## 🎉 Notifications

### Task Created
Footer updates: "+5 XP"

### Task Completed
Footer updates: "+10 XP"
Task gets strikethrough

### Pomodoro Completed
Footer updates: "+15 XP"

### Achievement Unlocked
Popup dialog:
```
┌─────────────────────────────────────┐
│  🏆 Achievement Unlocked!            │
├─────────────────────────────────────┤
│                                      │
│         🎯 First Steps               │
│                                      │
│    Complete your first task          │
│                                      │
│         +50 XP Bonus!                │
│                                      │
│              [ OK ]                  │
└─────────────────────────────────────┘
```

### Level Up
Similar popup with celebration message

---

## 📤 Export Dialog

When you click "📤 Export":
```
┌─────────────────────────────────────┐
│  Export Tasks                        │
├─────────────────────────────────────┤
│  Save as: tasks.csv                  │
│  Location: C:\Users\User\Documents\  │
│                                      │
│              Cancel    Save          │
└─────────────────────────────────────┘
```

After export:
```
┌─────────────────────────────────────┐
│  Success                             │
├─────────────────────────────────────┤
│  Tasks exported successfully!        │
│                                      │
│              [ OK ]                  │
└─────────────────────────────────────┘
```

---

## 🎮 Interactive Elements

### Hover Effects
- **Buttons**: Gradient reverses direction
- **Task Cards**: Slight background highlight
- **Achievement Badges**: Scale up slightly

### Click Effects
- **Buttons**: Darker gradient
- **Checkbox**: Checkmark appears
- **Task**: Selection highlight

### Animations
- **Progress Bars**: Smooth fill animation
- **Level Up**: XP bar fills smoothly
- **Theme Change**: Instant color transition

---

## 📊 Real Usage Example

### After 1 Week of Use

**Tasks Tab:**
```
15 tasks total
- 3 Urgent (red)
- 5 High (orange)
- 4 Medium (yellow)
- 3 Low (green)

8 completed ✅
7 in progress ⚡
```

**Pomodoro Tab:**
```
Timer: 15:23 (in progress)
Working on: "Finish project presentation"
Sessions completed: 12
```

**Analytics Tab:**
```
Level: 5 ⭐
XP: 320 / 500
Productivity Score: 65/100

Stats:
- 25 tasks created
- 15 tasks completed
- 12 pomodoros
- 7-day streak 🔥
- 60% completion rate

Achievements: 4/12 unlocked
✅ 🎯 First Steps
✅ ⭐ Getting Started
✅ 🔥 Week Warrior
✅ 🍅 Focus Beginner
```

---

## 🎨 Color Palette Reference

### Dark Theme Colors
```
Background Gradient:
  Start:  #0f0c29 (Deep Purple)
  Mid:    #302b63 (Purple)
  End:    #24243e (Dark Purple)

Primary Buttons:
  Start:  #f093fb (Pink)
  End:    #f5576c (Red)

Secondary Buttons:
  Start:  #4facfe (Blue)
  End:    #00f2fe (Cyan)

Text: #ffffff (White)
Cards: rgba(255,255,255,0.08)
```

### Light Theme Colors
```
Background Gradient:
  Start:  #f5f7fa (Light Gray)
  End:    #c3cfe2 (Blue Gray)

Primary Buttons:
  Start:  #667eea (Blue)
  End:    #764ba2 (Purple)

Text: #2c3e50 (Dark Gray)
Cards: rgba(255,255,255,0.9)
```

---

## 💡 Visual Tips

### Best Viewing
- **Window Size**: 1200x800 or larger
- **Screen**: 1920x1080 recommended
- **Scaling**: 100% (native resolution)

### Font Rendering
- **Font**: Segoe UI (Windows default)
- **Sizes**: 10pt (normal), 12pt (headers), 72pt (timer)
- **Weights**: Normal, Bold

### Animations
- **Frame Rate**: 60 FPS
- **Transitions**: Smooth color changes
- **Progress**: Animated bar fills

---

## 🎯 What to Look For

### Quality Indicators
✅ Smooth gradient backgrounds
✅ Rounded corners (10-15px)
✅ Consistent spacing
✅ Clear typography
✅ Vibrant colors
✅ Professional polish

### Interactive Feedback
✅ Buttons change on hover
✅ Progress bars animate
✅ Checkboxes respond instantly
✅ Dialogs appear smoothly

---

## 📱 Responsive Behavior

### Window Resizing
- Minimum: 1200x800
- Maximum: Unlimited
- Content: Scales proportionally
- Scrolling: Appears when needed

### Tab Switching
- Instant response
- Smooth transition
- State preserved

---

## 🌟 First Impression

When you launch TaskMaster Pro, you should immediately notice:

1. **Beautiful Design** - Stunning gradient background
2. **Professional Look** - Clean, modern interface
3. **Clear Layout** - Easy to understand
4. **Smooth Feel** - Responsive interactions
5. **Premium Quality** - Polished details

---

**This is what makes TaskMaster Pro special!** 🚀

*Crafted with attention to detail for maximum productivity* ✨
