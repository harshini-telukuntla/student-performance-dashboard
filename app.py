import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog, messagebox

df = None

# Load CSV File
def load_file():
    global df
    file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    if file_path:
        df = pd.read_csv(file_path)
        messagebox.showinfo("Success", "File Loaded Successfully!")

# Show Top Student
def show_top_student():
    if df is not None:
        df['Average'] = df.iloc[:, 1:].mean(axis=1)
        top = df.loc[df['Average'].idxmax()]
        messagebox.showinfo("Top Student", f"{top['Name']} with {top['Average']:.2f} marks")
    else:
        messagebox.showerror("Error", "Load file first!")

# Plot Subject Average
def plot_subject_avg():
    if df is not None:
        subject_avg = df.iloc[:, 1:].mean()
        subject_avg.plot(kind='bar')
        plt.title("Subject-wise Average")
        plt.show()
    else:
        messagebox.showerror("Error", "Load file first!")

# Plot Student Performance
def plot_student_avg():
    if df is not None:
        df['Average'] = df.iloc[:, 1:].mean(axis=1)
        df.plot(x='Name', y='Average', kind='bar')
        plt.title("Student Performance")
        plt.show()
    else:
        messagebox.showerror("Error", "Load file first!")

# Pie Chart
def pie_chart():
    if df is not None:
        subject_avg = df.iloc[:, 1:].mean()
        subject_avg.plot(kind='pie', autopct='%1.1f%%')
        plt.title("Subject Distribution")
        plt.ylabel("")
        plt.show()
    else:
        messagebox.showerror("Error", "Load file first!")

# GUI Window
root = tk.Tk()
root.title("Student Performance Dashboard")
root.geometry("400x350")

tk.Label(root, text="Student Dashboard", font=("Arial", 16)).pack(pady=10)

tk.Button(root, text="Load CSV File", command=load_file).pack(pady=5)
tk.Button(root, text="Show Top Student", command=show_top_student).pack(pady=5)
tk.Button(root, text="Subject Average Chart", command=plot_subject_avg).pack(pady=5)
tk.Button(root, text="Student Performance Chart", command=plot_student_avg).pack(pady=5)
tk.Button(root, text="Pie Chart", command=pie_chart).pack(pady=5)

root.mainloop()
