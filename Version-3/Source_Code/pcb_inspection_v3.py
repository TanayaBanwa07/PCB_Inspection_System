import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import os
from datetime import datetime


GRID_VAL = 60
SENSE_VAL = 10

class ZoomableCanvas(tk.Canvas):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs, bg="black", highlightthickness=0)
        self.image_orig = None
        self.tk_img = None

    def set_image(self, cv2_img):
        if cv2_img is None: return
        img_rgb = cv2.cvtColor(cv2_img, cv2.COLOR_BGR2RGB)
        self.image_orig = Image.fromarray(img_rgb)
        self.show_full()

    def get_relative_coords(self, event_x, event_y):
        pw, ph = self.winfo_width(), self.winfo_height()
        if self.image_orig is None: return 0, 0
        w, h = self.image_orig.size
        scale = min(pw/w, ph/h)
        nw, nh = int(w*scale), int(h*scale)
        x_offset = (pw - nw) // 2
        y_offset = (ph - nh) // 2
        rel_x = (event_x - x_offset) / nw
        rel_y = (event_y - y_offset) / nh
        return max(0, min(1, rel_x)), max(0, min(1, rel_y))

    def sync_zoom(self, rel_x, rel_y):
        if self.image_orig is None: return
        w, h = self.image_orig.size
        base_size = max(w, h) // 5  
        center_x, center_y = int(rel_x * w), int(rel_y * h)
        x1, y1 = center_x - base_size // 2, center_y - base_size // 2
        x2, y2 = x1 + base_size, y1 + base_size
        if x1 < 0: x1, x2 = 0, base_size
        if x2 > w: x2, x1 = w, w - base_size
        if y1 < 0: y1, y2 = 0, base_size
        if y2 > h: y2, y1 = h, h - base_size
        crop = self.image_orig.crop((max(0,x1), max(0,y1), min(w,x2), min(h,y2)))
        self.render_zoom(crop)

    def render_zoom(self, pil_img):
        pw, ph = self.winfo_width(), self.winfo_height()
        display_img = pil_img.resize((pw, ph), Image.Resampling.LANCZOS)
        self.tk_img = ImageTk.PhotoImage(display_img)
        self.delete("all")
        self.create_image(pw//2, ph//2, image=self.tk_img, anchor="center")

    def show_full(self):
        if self.image_orig is None: return
        pw, ph = self.winfo_width(), self.winfo_height()
        display_img = self.image_orig.copy()
        display_img.thumbnail((pw, ph), Image.Resampling.LANCZOS)
        self.tk_img = ImageTk.PhotoImage(display_img)
        self.delete("all")
        self.create_image(pw//2, ph//2, image=self.tk_img, anchor="center")

    def clear(self):
        self.delete("all")
        self.image_orig = None


ref_img = test_img = last_res_clean = last_res_grid = None
cur_match = cur_mismatch = 0

def load_ref():
    global ref_img
    path = filedialog.askopenfilename()
    if path:
        ref_img = cv2.imread(path)
        if ref_img is not None: ref_panel.set_image(ref_img)

def load_test():
    global test_img
    path = filedialog.askopenfilename()
    if path:
        test_img = cv2.imread(path)
        if test_img is not None: show_static(test_img, test_panel_static)

def show_static(img, label_ctrl):
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    label_ctrl.update_idletasks()
    pw, ph = label_ctrl.winfo_width(), label_ctrl.winfo_height()
    if pw < 50: pw, ph = 330, 500
    h, w = img_rgb.shape[:2]
    scale = min(pw/w, ph/h)
    nw, nh = int(w*scale), int(h*scale)
    resized = cv2.resize(img_rgb, (nw, nh))
    tk_img = ImageTk.PhotoImage(Image.fromarray(resized))
    label_ctrl.config(image=tk_img); label_ctrl.image = tk_img

def compare_logic():
    global last_res_clean, last_res_grid, cur_match, cur_mismatch
    if ref_img is None or test_img is None: return
    t_img = test_img.copy()
    if ref_img.shape != t_img.shape:
        t_img = cv2.resize(t_img, (ref_img.shape[1], ref_img.shape[0]))
    ref_gray, test_gray = cv2.cvtColor(ref_img, cv2.COLOR_BGR2GRAY), cv2.cvtColor(t_img, cv2.COLOR_BGR2GRAY)
    grid_view, clean_view = t_img.copy(), t_img.copy()
    h, w = t_img.shape[:2]
    cell_h, cell_w = h // GRID_VAL, w // GRID_VAL
    match_count = 0
    for i in range(GRID_VAL):
        for j in range(GRID_VAL):
            y1, y2, x1, x2 = i*cell_h, (i+1)*cell_h, j*cell_w, (j+1)*cell_w
            diff = cv2.absdiff(ref_gray[y1:y2, x1:x2], test_gray[y1:y2, x1:x2])
            if np.mean(diff) > SENSE_VAL:
                overlay = np.full_like(t_img[y1:y2, x1:x2], (0, 0, 255))
                grid_view[y1:y2, x1:x2] = cv2.addWeighted(grid_view[y1:y2, x1:x2], 0.7, overlay, 0.3, 0)
                clean_view[y1:y2, x1:x2] = cv2.addWeighted(clean_view[y1:y2, x1:x2], 0.5, overlay, 0.5, 0)
            else:
                grid_view[y1:y2, x1:x2] = cv2.addWeighted(grid_view[y1:y2, x1:x2], 0.7, np.full_like(t_img[y1:y2, x1:x2], (0, 255, 0)), 0.3, 0)
                match_count += 1
    last_res_clean, last_res_grid = clean_view, grid_view.copy()
    for i in range(1, GRID_VAL):
        cv2.line(last_res_grid, (0, i * h // GRID_VAL), (w, i * h // GRID_VAL), (255, 255, 0), 1)
        cv2.line(last_res_grid, (i * w // GRID_VAL, 0), (i * w // GRID_VAL, h), (255, 255, 0), 1)
    show_static(last_res_grid, result_grid_static)
    result_clean_panel.set_image(last_res_clean)
    cur_match = (match_count / (GRID_VAL**2)) * 100
    cur_mismatch = 100 - cur_match
    match_val.config(text=f"{cur_match:.2f}%")
    mismatch_val.config(text=f"{cur_mismatch:.2f}%")
    status_label.config(text="✅ Comparison Done! Reports are ready to save.", fg="green")

def on_mouse_move_clean(event):
    if last_res_clean is None: return
    rx, ry = result_clean_panel.get_relative_coords(event.x, event.y)
    ref_panel.sync_zoom(rx, ry); result_clean_panel.sync_zoom(rx, ry)

def on_mouse_leave(event):
    if last_res_clean is None: return
    ref_panel.show_full(); result_clean_panel.show_full()

def save_results():
    if last_res_clean is None: return
    folder_name = save_entry.get().strip()
    if not folder_name:
        status_label.config(text="⚠️ Please enter a folder name!", fg="red"); return
    try:
        base_path = os.path.join(os.path.expanduser("~"), "Documents", "PCB_Inspection_Results", folder_name)
        os.makedirs(base_path, exist_ok=True)
        ts = datetime.now().strftime("%H%M%S_%d%m%y")
        
       
        cv2.imwrite(os.path.join(base_path, f"{ts}_Reference.jpg"), ref_img)
        cv2.imwrite(os.path.join(base_path, f"{ts}_Test.jpg"), test_img)
        cv2.imwrite(os.path.join(base_path, f"{ts}_Grid_Result.jpg"), last_res_grid)
        cv2.imwrite(os.path.join(base_path, f"{ts}_Clean_Result.jpg"), last_res_clean)
        
       
        report_path = os.path.join(base_path, f"{ts}_Inspection_Report.txt")
        with open(report_path, "w") as f:
            f.write("="*30 + "\n")
            f.write(" PCB INSPECTION REPORT\n")
            f.write("="*30 + "\n")
            f.write(f"Folder Name: {folder_name}\n")
            f.write(f"Timestamp:   {ts}\n")
            f.write(f"Match:       {cur_match:.2f}%\n")
            f.write(f"Mismatch:    {cur_mismatch:.2f}%\n")
            f.write("="*30 + "\n")
            f.write("Status: Completed\n")
        
        status_label.config(text=f"📂 Images & Report saved successfully!", fg="blue")
        os.startfile(base_path)
    except Exception as e:
        status_label.config(text=f"❌ Error during save: {e}", fg="red")

def on_closing():
    if messagebox.askyesno("Exit Confirmation", "Do you want to close the PCB Inspection System?"): root.destroy()


root = tk.Tk(); root.title("PCB Inspection System v4.5"); root.geometry("1400x900")
root.protocol("WM_DELETE_WINDOW", on_closing)
tabs = ttk.Notebook(root); tab1 = tk.Frame(tabs); tabs.add(tab1, text=" Inspection System "); tabs.pack(expand=True, fill="both")
main = tk.Frame(tab1, padx=10, pady=10); main.pack(fill="both", expand=True)

display_frame = tk.Frame(main); display_frame.pack(fill="x")

def create_box(parent, title, browse=False, cmd=None, zoom=False):
    box = tk.LabelFrame(parent, text=title, font=("Arial", 10, "bold"))
    box.pack(side="left", padx=5, expand=True)
    box.config(width=330, height=500); box.pack_propagate(False)
    p = ZoomableCanvas(box) if zoom else tk.Label(box, bg="black")
    p.pack(fill="both", expand=True, padx=5, pady=5)
    if browse: tk.Button(box, text="Browse", command=cmd, bg="#2196F3", fg="white").pack(pady=2)
    return p

ref_panel = create_box(display_frame, "Reference Image", True, load_ref, zoom=True)
test_panel_static = create_box(display_frame, "Test Image", True, load_test)
result_grid_static = create_box(display_frame, "Result (Grid View)")
result_clean_panel = create_box(display_frame, "Result (Clean View - HOVER HERE)", zoom=True)

result_clean_panel.bind("<Motion>", on_mouse_move_clean)
result_clean_panel.bind("<Leave>", on_mouse_leave)

stats_f = tk.Frame(main); stats_f.pack(pady=10)
tk.Label(stats_f, text="Match: ", font=("Arial", 12, "bold"), fg="blue").pack(side="left")
match_val = tk.Label(stats_f, text="--%", font=("Arial", 12, "bold"), fg="green"); match_val.pack(side="left", padx=10)
tk.Label(stats_f, text="Mismatch: ", font=("Arial", 12, "bold"), fg="blue").pack(side="left")
mismatch_val = tk.Label(stats_f, text="--%", font=("Arial", 12, "bold"), fg="red"); mismatch_val.pack(side="left", padx=10)

tk.Button(main, text="🔍 Run Comparison", font=("Arial", 12, "bold"), command=compare_logic, bg="#4CAF50", fg="white", width=30).pack(pady=10)

save_f = tk.Frame(main); save_f.pack(pady=5)
tk.Label(save_f, text="💾 Save folder name: ", font=("Arial", 10, "bold")).pack(side="left")
save_entry = tk.Entry(save_f, width=30); save_entry.pack(side="left", padx=5)
tk.Button(save_f, text="Save Results & Report", command=save_results, bg="#2196F3", fg="white").pack(side="left")

status_label = tk.Label(main, text="Ready", font=("Arial", 10, "bold"), height=2); status_label.pack(fill="x")

bot_f = tk.Frame(main); bot_f.pack(pady=10)
tk.Button(bot_f, text="🗑️ Clear All", command=lambda: [ref_panel.clear(), result_clean_panel.clear(), test_panel_static.config(image=""), result_grid_static.config(image="")], bg="#FF9800", fg="white", width=15).pack(side="left", padx=10)
tk.Button(bot_f, text="❌ Close", command=on_closing, bg="#F44336", fg="white", width=15).pack(side="left", padx=10)

root.mainloop()