import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
from datetime import datetime, timedelta
import json
import os

class ScreenTimeDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("DASHBOARD")
        self.root.geometry("1400x900")
        self.root.configure(bg='#1a1a1a')
        self.root.minsize(1200, 800)
        
        # Sample data based on the images provided
        self.screen_time_data = {
            '2024-09-11': {'total': '7 hr, 32 min', 'apps': [
                {'name': 'Facebook', 'time': '4 hr, 32 min', 'icon': '📘'},
                {'name': 'YouTube', 'time': '51 minutes', 'icon': '📺'},
                {'name': 'Messenger', 'time': '39 minutes', 'icon': '💬'},
                {'name': 'Instagram', 'time': '35 minutes', 'icon': '📷'},
                {'name': 'Mobile Legends', 'time': '32 minutes', 'icon': '🎮'}
            ]},
            '2024-09-12': {'total': '6 hr, 32 min', 'apps': [
                {'name': 'Facebook', 'time': '1 hr, 45 min', 'icon': '📘'},
                {'name': 'Chrome', 'time': '1 hr, 9 min', 'icon': '🌐'},
                {'name': 'YouTube', 'time': '1 hr, 2 min', 'icon': '📺'},
                {'name': 'Messenger', 'time': '51 minutes', 'icon': '💬'},
                {'name': 'Call of Duty', 'time': '35 minutes', 'icon': '🎯'}
            ]},
            '2024-09-13': {'total': '6 hr, 24 min', 'apps': [
                {'name': 'Facebook', 'time': '2 hr, 48 min', 'icon': '📘'},
                {'name': 'Messenger', 'time': '1 hr, 47 min', 'icon': '💬'},
                {'name': 'TikTok', 'time': '40 minutes', 'icon': '🎵'},
                {'name': 'Chrome', 'time': '24 minutes', 'icon': '🌐'},
                {'name': 'YouTube', 'time': '15 minutes', 'icon': '📺'}
            ]},
            '2024-09-14': {'total': '6 hr, 15 min', 'apps': [
                {'name': 'Facebook', 'time': '2 hr, 7 min', 'icon': '📘'},
                {'name': 'Mobile Legends', 'time': '1 hr, 45 min', 'icon': '🎮'},
                {'name': 'Messenger', 'time': '46 minutes', 'icon': '💬'},
                {'name': 'Chrome', 'time': '22 minutes', 'icon': '🌐'},
                {'name': 'Instagram', 'time': '14 minutes', 'icon': '📷'}
            ]},
            '2024-09-15': {'total': '8 hr, 54 min', 'apps': [
                {'name': 'BiliBili', 'time': '2 hr, 48 min', 'icon': '📱'},
                {'name': 'Facebook', 'time': '2 hr, 7 min', 'icon': '📘'},
                {'name': 'Chrome', 'time': '1 hr, 30 min', 'icon': '🌐'},
                {'name': 'Call of Duty', 'time': '1 hr, 12 min', 'icon': '🎯'},
                {'name': 'TikTok', 'time': '38 minutes', 'icon': '🎵'}
            ]},
            '2024-09-16': {'total': '8 hr, 58 min', 'apps': [
                {'name': 'Facebook', 'time': '2 hr, 50 min', 'icon': '📘'},
                {'name': 'MovieBox', 'time': '2 hr, 5 min', 'icon': '🎬'},
                {'name': 'BiliBili', 'time': '1 hr, 20 min', 'icon': '📱'},
                {'name': 'Chrome', 'time': '53 minutes', 'icon': '🌐'},
                {'name': 'Call of Duty', 'time': '31 minutes', 'icon': '🎯'}
            ]},
            '2024-09-17': {'total': '8 hr, 1 min', 'apps': [
                {'name': 'Facebook', 'time': '2 hr, 32 min', 'icon': '📘'},
                {'name': 'Messenger', 'time': '1 hr, 17 min', 'icon': '💬'},
                {'name': 'YouTube', 'time': '1 hr, 11 min', 'icon': '📺'},
                {'name': 'TikTok', 'time': '1 hr, 1 min', 'icon': '🎵'},
                {'name': 'Call of Duty', 'time': '53 minutes', 'icon': '🎯'},
                {'name': 'My factory', 'time': '24 minutes', 'icon': '🏭'}
            ]},
            '2024-09-18': {'total': '41 minutes', 'apps': [
                {'name': 'Facebook', 'time': '23 minutes', 'icon': '📘'},
                {'name': 'Messenger', 'time': '9 minutes', 'icon': '💬'},
                {'name': 'YouTube', 'time': '8 minutes', 'icon': '📺'},
                {'name': 'Chrome', 'time': '5 minutes', 'icon': '🌐'},
                {'name': 'DITO', 'time': '1 minute', 'icon': '📶'},
                {'name': 'TikTok', 'time': '1 minute', 'icon': '🎵'}
            ]}
        }
        
        # Current selected date
        self.current_date = '2024-09-18'
        self.dates = sorted(self.screen_time_data.keys())
        
        self.setup_ui()
        self.update_display()
        
    def setup_ui(self):
        # Main container with dark theme
        main_frame = tk.Frame(self.root, bg='#1a1a1a')
        main_frame.pack(fill='both', expand=True)
        
        # Modern title bar
        title_bar = tk.Frame(main_frame, bg='#2d2d2d', height=60)
        title_bar.pack(fill='x', padx=0, pady=0)
        title_bar.pack_propagate(False)
        
        # Title with modern styling
        title_label = tk.Label(title_bar, text="DASHBOARD", 
                             font=('Segoe UI', 24, 'bold'), 
                             bg='#2d2d2d', fg='#ffffff')
        title_label.pack(side='left', padx=30, pady=15)
        
        
        # Content area with padding
        content_frame = tk.Frame(main_frame, bg='#1a1a1a')
        content_frame.pack(fill='both', expand=True, padx=30, pady=30)
        
        # Screen time summary with modern card design
        summary_frame = tk.Frame(content_frame, bg='#2d2d2d', relief='flat', bd=0)
        summary_frame.pack(fill='x', pady=(0, 25))
        
        # Add subtle border effect
        summary_border = tk.Frame(summary_frame, bg='#404040', height=1)
        summary_border.pack(fill='x', side='bottom')
        
        # Day navigation controls above the time display
        nav_controls_frame = tk.Frame(summary_frame, bg='#2d2d2d')
        nav_controls_frame.pack(fill='x', padx=25, pady=(20, 15))
        
        # Navigation controls
        self.prev_btn = tk.Button(nav_controls_frame, text="◀", font=('Segoe UI', 16), 
                                bg='#404040', fg='#ffffff', bd=0, padx=20, pady=8,
                                command=self.prev_day, relief='flat')
        self.prev_btn.pack(side='left')
        
        self.nav_date_label = tk.Label(nav_controls_frame, text="", 
                                     font=('Segoe UI', 16, 'bold'), 
                                     bg='#2d2d2d', fg='#ffffff')
        self.nav_date_label.pack(side='left', padx=30)
        
        self.next_btn = tk.Button(nav_controls_frame, text="▶", font=('Segoe UI', 16), 
                                bg='#404040', fg='#ffffff', bd=0, padx=20, pady=8,
                                command=self.next_day, relief='flat')
        self.next_btn.pack(side='left')
        
        # Total time display with enhanced typography
        self.total_time_label = tk.Label(summary_frame, text="", 
                                       font=('Segoe UI', 48, 'bold'), 
                                       bg='#2d2d2d', fg='#00d4ff')
        self.total_time_label.pack(anchor='w', padx=30, pady=(10, 15))
        
        # Date display with softer styling
        self.date_label = tk.Label(summary_frame, text="", 
                                 font=('Segoe UI', 16), 
                                 bg='#2d2d2d', fg='#a0a0a0')
        self.date_label.pack(anchor='w', padx=30, pady=(0, 25))
        
        # Charts frame with enhanced spacing
        charts_frame = tk.Frame(content_frame, bg='#2d2d2d', relief='flat', bd=0)
        charts_frame.pack(fill='both', expand=True, pady=(0, 30))
        
        # Add subtle border effect
        charts_border = tk.Frame(charts_frame, bg='#404040', height=1)
        charts_border.pack(fill='x', side='bottom')
        
        # Create matplotlib figure with dark theme and better proportions
        self.fig = Figure(figsize=(16, 7), dpi=100, facecolor='#2d2d2d')
        
        # Bar chart (left side) - 60% width
        self.ax_bar = self.fig.add_subplot(121)
        self.ax_bar.set_facecolor('#2d2d2d')
        
        # Pie chart (right side) - 40% width
        self.ax_pie = self.fig.add_subplot(122)
        self.ax_pie.set_facecolor('#2d2d2d')
        
        # Adjust subplot spacing to prevent legend overlap
        self.fig.subplots_adjust(left=0.08, right=0.75, top=0.9, bottom=0.1, wspace=0.3)
        
        # Canvas for matplotlib with centered alignment
        canvas_frame = tk.Frame(charts_frame, bg='#2d2d2d')
        canvas_frame.pack(expand=True, fill='both')
        
        self.canvas = FigureCanvasTkAgg(self.fig, canvas_frame)
        self.canvas.get_tk_widget().pack(expand=True, fill='both', padx=30, pady=30)
        
        
        # App usage list with modern card design
        list_frame = tk.Frame(content_frame, bg='#2d2d2d', relief='flat', bd=0)
        list_frame.pack(fill='both', expand=True)
        
        # Add subtle border effect
        list_border = tk.Frame(list_frame, bg='#404040', height=1)
        list_border.pack(fill='x', side='bottom')
        
        # Scrollable frame for app list
        canvas = tk.Canvas(list_frame, bg='#2d2d2d', highlightthickness=0)
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg='#2d2d2d')
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=25, pady=25)
        scrollbar.pack(side="right", fill="y", pady=25)
        
        # Bind mousewheel to canvas
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
    
    def update_display(self):
        # Update total time and date
        data = self.screen_time_data[self.current_date]
        self.total_time_label.config(text=data['total'])
        
        # Format date
        date_obj = datetime.strptime(self.current_date, '%Y-%m-%d')
        formatted_date = date_obj.strftime('%a, %b %d')
        self.date_label.config(text=formatted_date)
        self.nav_date_label.config(text=formatted_date)
        
        # Update charts
        self.update_weekly_chart()
        self.update_pie_chart()
        
        # Update app list
        self.update_app_list(data['apps'])
        
        # Update navigation buttons
        current_index = self.dates.index(self.current_date)
        self.prev_btn.config(state='normal' if current_index > 0 else 'disabled')
        self.next_btn.config(state='normal' if current_index < len(self.dates) - 1 else 'disabled')
    
    def update_weekly_chart(self):
        self.ax_bar.clear()
        
        # Get weekly data
        days = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
        hours = []
        colors = []
        
        # Get data for the week containing current date
        current_date_obj = datetime.strptime(self.current_date, '%Y-%m-%d')
        week_start = current_date_obj - timedelta(days=current_date_obj.weekday())
        
        for i in range(7):
            date_str = (week_start + timedelta(days=i)).strftime('%Y-%m-%d')
            if date_str in self.screen_time_data:
                # Convert time string to hours
                time_str = self.screen_time_data[date_str]['total']
                hours.append(self.parse_time_to_hours(time_str))
                # Highlight current day
                colors.append('#1f77b4' if date_str == self.current_date else '#87ceeb')
            else:
                hours.append(0)
                colors.append('#87ceeb')
        
        # Create bar chart with enhanced styling
        bars = self.ax_bar.bar(days, hours, color=colors, alpha=0.8, edgecolor='#404040', linewidth=1)
        self.ax_bar.set_ylabel('Hours', color='#ffffff', fontsize=14, fontweight='bold')
        self.ax_bar.set_title('Weekly Screen Time', color='#ffffff', fontsize=16, fontweight='bold', pad=25)
        self.ax_bar.set_ylim(0, max(hours) * 1.2 if max(hours) > 0 else 10)
        
        # Style axes with better typography
        self.ax_bar.tick_params(colors='#a0a0a0', labelsize=12)
        self.ax_bar.set_facecolor('#2d2d2d')
        
        # Add value labels on bars with larger font
        for bar, hour in zip(bars, hours):
            if hour > 0:
                height = bar.get_height()
                self.ax_bar.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                           f'{hour:.1f}h', ha='center', va='bottom', 
                           fontsize=12, color='#ffffff', fontweight='bold')
        
        self.ax_bar.grid(True, alpha=0.2, color='#404040')
        self.ax_bar.spines['bottom'].set_color('#404040')
        self.ax_bar.spines['left'].set_color('#404040')
        self.ax_bar.spines['top'].set_visible(False)
        self.ax_bar.spines['right'].set_visible(False)
        self.canvas.draw()
    
    def update_pie_chart(self):
        self.ax_pie.clear()
        
        # Get current day's app data
        data = self.screen_time_data[self.current_date]
        apps = data['apps']
        
        if not apps:
            self.ax_pie.text(0.5, 0.5, 'No app data', ha='center', va='center', 
                           transform=self.ax_pie.transAxes, fontsize=12)
            self.ax_pie.set_title('App Usage Distribution')
            self.canvas.draw()
            return
        
        # Calculate app usage in minutes
        app_names = []
        app_minutes = []
        
        for app in apps:
            app_names.append(app['name'])
            app_minutes.append(self.parse_time_to_minutes(app['time']))
        
        # Only show apps with usage > 0
        filtered_data = [(name, minutes) for name, minutes in zip(app_names, app_minutes) if minutes > 0]
        
        if not filtered_data:
            self.ax_pie.text(0.5, 0.5, 'No usage data', ha='center', va='center', 
                           transform=self.ax_pie.transAxes, fontsize=14, color='#a0a0a0')
            self.ax_pie.set_title('App Usage Distribution', color='#ffffff', fontsize=16, fontweight='bold', pad=25)
            self.canvas.draw()
            return
        
        # Separate names and values
        names, minutes = zip(*filtered_data)
        
        # If too many apps, group small ones as "Others"
        if len(names) > 6:
            # Sort by usage and keep top 5, group rest as "Others"
            sorted_data = sorted(zip(names, minutes), key=lambda x: x[1], reverse=True)
            top_apps = sorted_data[:5]
            others_minutes = sum(minutes for _, minutes in sorted_data[5:])
            
            if others_minutes > 0:
                names = [name for name, _ in top_apps] + ['Others']
                minutes = [minutes for _, minutes in top_apps] + [others_minutes]
            else:
                names = [name for name, _ in top_apps]
                minutes = [minutes for _, minutes in top_apps]
        
        # Create consistent color palette based on app categories
        colors = self.get_app_colors(names)
        
        # Create pie chart without percentage text to avoid overlap
        wedges, texts, autotexts = self.ax_pie.pie(minutes, labels=None, colors=colors, 
                                                  autopct='', startangle=90,
                                                  pctdistance=0.85, labeldistance=1.1)
        
        self.ax_pie.set_title('App Usage Distribution', color='#ffffff', fontsize=16, fontweight='bold', pad=25)
        
        # Create compact legend to prevent overlapping
        legend_labels = []
        for i, name in enumerate(names):
            time_str = self.format_minutes_to_readable(minutes[i])
            # Truncate long app names more aggressively
            display_name = name[:12] + '...' if len(name) > 12 else name
            legend_labels.append(f'{display_name}: {time_str}')
        
        # Position legend with more space to prevent overlap
        legend = self.ax_pie.legend(wedges, legend_labels, title="Apps & Time", 
                          loc="center left", bbox_to_anchor=(1.15, 0, 0.5, 1),
                          fontsize=9, title_fontsize=10, frameon=True)
        legend.get_frame().set_facecolor('#2d2d2d')
        legend.get_frame().set_edgecolor('#404040')
        legend.get_frame().set_alpha(0.9)
        legend.get_title().set_color('#ffffff')
        for text in legend.get_texts():
            text.set_color('#a0a0a0')
        
        # Style the pie chart
        self.ax_pie.set_facecolor('#2d2d2d')
        
        # Adjust layout to prevent overlap
        self.fig.tight_layout()
        
        self.canvas.draw()
    
    def get_app_colors(self, app_names):
        """Get high-contrast colors for better pie chart visibility"""
        # High-contrast color palette for better distinction
        high_contrast_colors = [
            '#FF6B6B',  # Red
            '#4ECDC4',  # Teal
            '#45B7D1',  # Blue
            '#96CEB4',  # Green
            '#FFEAA7',  # Yellow
            '#DDA0DD',  # Plum
            '#FFB347',  # Orange
            '#98D8C8',  # Mint
            '#F7DC6F',  # Gold
            '#BB8FCE',  # Lavender
            '#85C1E9',  # Light Blue
            '#F8C471',  # Peach
            '#82E0AA',  # Light Green
            '#F1948A',  # Light Red
            '#D7BDE2',  # Light Purple
            '#AED6F1',  # Sky Blue
            '#A9DFBF',  # Light Mint
            '#F9E79F',  # Light Yellow
            '#D5DBDB',  # Light Gray
            '#FADBD8'   # Light Pink
        ]
        
        # Assign colors based on app categories with high contrast
        color_map = {
            # Social apps - Distinct colors
            'Facebook': '#1877F2', 'Messenger': '#00BFA5', 'Instagram': '#E4405F', 'Twitter': '#1DA1F2',
            'WhatsApp': '#25D366', 'Telegram': '#0088CC', 'Discord': '#5865F2',
            
            # Video apps - High contrast colors
            'YouTube': '#FF0000', 'TikTok': '#FF0050', 'BiliBili': '#00A1D6', 'MovieBox': '#FF6B35',
            'Netflix': '#E50914', 'Twitch': '#9146FF',
            
            # Browsers - Distinct blues and greens
            'Chrome': '#4285F4', 'Safari': '#007AFF', 'Firefox': '#FF9500', 'Edge': '#0078D4',
            
            # Games - Bright, contrasting colors
            'Mobile Legends': '#FF6B35', 'Call of Duty': '#FFD700', 'PUBG': '#FF4500',
            'Among Us': '#FF69B4', 'Fortnite': '#00CED1',
            
            # Productivity - Purple and orange tones
            'Gmail': '#EA4335', 'Outlook': '#0078D4', 'Calendar': '#4285F4',
            'Notes': '#FF9500', 'Reminders': '#FF6B35',
            
            # Communication - Cyan and blue tones
            'Skype': '#00AFF0', 'Zoom': '#2D8CFF', 'Teams': '#6264A7',
            
            # Others - Distinct colors
            'DITO': '#FF6B35', 'My factory': '#32CD32'
        }
        
        colors = []
        used_colors = set()
        
        for name in app_names:
            if name in color_map:
                color = color_map[name]
                colors.append(color)
                used_colors.add(color)
            else:
                # Find an unused high-contrast color
                for color in high_contrast_colors:
                    if color not in used_colors:
                        colors.append(color)
                        used_colors.add(color)
                        break
                else:
                    # Fallback to a default high-contrast color
                    colors.append('#FF6B6B')
        
        return colors
    
    def parse_time_to_minutes(self, time_str):
        """Convert time string to minutes"""
        try:
            if 'hr' in time_str and 'min' in time_str:
                parts = time_str.split(',')
                hours = int(parts[0].split()[0])
                minutes = int(parts[1].split()[0])
                return hours * 60 + minutes
            elif 'hr' in time_str:
                return int(time_str.split()[0]) * 60
            elif 'min' in time_str:
                return int(time_str.split()[0])
            else:
                return 0
        except:
            return 0
    
    def format_minutes_to_readable(self, minutes):
        """Convert minutes to readable format"""
        if minutes >= 60:
            hours = minutes // 60
            remaining_minutes = minutes % 60
            if remaining_minutes == 0:
                return f'{hours}hr'
            else:
                return f'{hours}hr {remaining_minutes}min'
        else:
            return f'{minutes}min'
    
    def update_app_list(self, apps):
        # Clear existing widgets
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        # Add app items with enhanced card styling
        for i, app in enumerate(apps):
            # Create card frame with subtle border
            app_frame = tk.Frame(self.scrollable_frame, bg='#404040', height=80, relief='flat', bd=0)
            app_frame.pack(fill='x', padx=15, pady=8)
            app_frame.pack_propagate(False)
            
            # Inner frame for content
            inner_frame = tk.Frame(app_frame, bg='#2d2d2d', height=78)
            inner_frame.pack(fill='both', expand=True, padx=1, pady=1)
            inner_frame.pack_propagate(False)
            
            # App icon with larger size
            icon_label = tk.Label(inner_frame, text=app['icon'], font=('Segoe UI', 28), 
                                bg='#2d2d2d', fg='#ffffff')
            icon_label.pack(side='left', padx=(25, 25), pady=25)
            
            # App name with enhanced typography
            name_label = tk.Label(inner_frame, text=app['name'], font=('Segoe UI', 18, 'bold'), 
                                bg='#2d2d2d', fg='#ffffff', anchor='w')
            name_label.pack(side='left', fill='x', expand=True, pady=25)
            
            # Timer icon
            timer_label = tk.Label(inner_frame, text="⏱", font=('Segoe UI', 16), 
                                 bg='#2d2d2d', fg='#00d4ff')
            timer_label.pack(side='right', padx=(15, 25), pady=25)
            
            # App time with larger, bold typography
            time_label = tk.Label(inner_frame, text=app['time'], font=('Segoe UI', 16, 'bold'), 
                                bg='#2d2d2d', fg='#00d4ff')
            time_label.pack(side='right', padx=(15, 15), pady=25)
    
    def parse_time_to_hours(self, time_str):
        """Convert time string like '7 hr, 32 min' to decimal hours"""
        try:
            if 'hr' in time_str and 'min' in time_str:
                parts = time_str.split(',')
                hours = int(parts[0].split()[0])
                minutes = int(parts[1].split()[0])
                return hours + minutes / 60.0
            elif 'hr' in time_str:
                return int(time_str.split()[0])
            elif 'min' in time_str:
                return int(time_str.split()[0]) / 60.0
            else:
                return 0
        except:
            return 0
    
    def prev_day(self):
        current_index = self.dates.index(self.current_date)
        if current_index > 0:
            self.current_date = self.dates[current_index - 1]
        self.update_display()
    
    def next_day(self):
        current_index = self.dates.index(self.current_date)
        if current_index < len(self.dates) - 1:
            self.current_date = self.dates[current_index + 1]
        self.update_display()
    

def main():
    root = tk.Tk()
    app = ScreenTimeDashboard(root)
    root.mainloop()

if __name__ == "__main__":
    main()
