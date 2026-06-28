import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os
from datetime import datetime

# Global variables
ref_img = None
test_img = None
last_result = None
last_match = 0
last_mismatch = 0

# Global handles for labels
match_val_label = None
mismatch_val_label = None

def compare_pcb_grids(ref_img, test_img):
    if ref_img.shape != test_img.shape:
        test_img = cv2.resize(test_img, (ref_img.shape[1], ref_img.shape[0]))

    ref_gray = cv2.cvtColor(ref_img, cv2.COLOR_BGR2GRAY)
    test_gray = cv2.cvtColor(test_img, cv2.COLOR_BGR2GRAY)

    overlay = test_img.copy()
    rows, cols = 60, 60
    cell_h = overlay.shape[0] // rows
    cell_w = overlay.shape[1] // cols

    match_count = 0
    total = rows * cols

    for i in range(rows):
        for j in range(cols):
            y1, y2 = i * cell_h, (i + 1) * cell_h
            x1, x2 = j * cell_w, (j + 1) * cell_w
            diff = cv2.absdiff(ref_gray[y1:y2, x1:x2], test_gray[y1:y2, x1:x2])

            if np.mean(diff) > 10:
                color = (0, 0, 255) 
            else:
                color = (0, 255, 0)
                match_count += 1

            overlay[y1:y2, x1:x2] = cv2.addWeighted(
                overlay[y1:y2, x1:x2], 0.7,
                np.full_like(overlay[y1:y2, x1:x2], color), 0.3, 0
            )

    match_p = (match_count / total) * 100
    mismatch_p = 100 - match_p
    return overlay, match_p, mismatch_p

def draw_grid(img):
    h, w = img.shape[:2]
    for i in range(1, 60):
        cv2.line(img, (0, i * h // 60), (w, i * h // 60), (255, 255, 0), 1)
        cv2.line(img, (i * w // 60, 0), (i * w // 60, h), (255, 255, 0), 1)
    return img

def show_image(img, panel):
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    panel.update_idletasks()
    frame_w, frame_h = panel.winfo_width(), panel.winfo_height()
    if frame_w < 50: frame_w, frame_h = 400, 300

    h, w = img_rgb.shape[:2]
    scale = min(frame_w / w, frame_h / h)
    nw, nh = int(w * scale), int(h * scale)

    resized = cv2.resize(img_rgb, (nw, nh))
    canvas = np.zeros((frame_h, frame_w, 3), dtype=np.uint8)
    y_off, x_off = (frame_h - nh) // 2, (frame_w - nw) // 2
    canvas[y_off:y_off+nh, x_off:x_off+nw] = resized
    
    img_tk = ImageTk.PhotoImage(Image.fromarray(canvas))
    panel.config(image=img_tk)
    panel.image = img_tk

def load_ref():
    global ref_img
    path = filedialog.askopenfilename()
    if path:
        ref_img = cv2.imread(path)
        show_image(ref_img, ref_panel)

def load_test():
    global test_img
    path = filedialog.askopenfilename()
    if path:
        test_img = cv2.imread(path)
        show_image(test_img, test_panel)

def process():
    global last_result, last_match, last_mismatch
    if ref_img is None or test_img is None:
        status_label.config(text="⚠️ Please load both images first!", fg="red")
        return

    result, match, mismatch = compare_pcb_grids(ref_img, test_img)
    last_result, last_match, last_mismatch = draw_grid(result), match, mismatch
    show_image(last_result, result_panel)

    match_val_label.config(text=f"{match:.2f}%")
    mismatch_val_label.config(text=f"{mismatch:.2f}%")
    status_label.config(text="✅ Comparison Complete!", fg="#2E7D32")

def save_custom():
    if last_result is None:
        status_label.config(text="⚠️ Perform comparison before saving!", fg="red")
        return

    user_name = save_entry.get().strip()
    if user_name == "":
        status_label.config(text="⚠️ Please enter a file name!", fg="red")
        return

    try:
        # Saving to the User's Documents folder
        docs_path = os.path.join(os.path.expanduser("~"), "Documents", "PCB_Inspection_Results")
        os.makedirs(docs_path, exist_ok=True)
        
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        cv2.imwrite(os.path.join(docs_path, f"{user_name}_Ref_{ts}.jpg"), ref_img)
        cv2.imwrite(os.path.join(docs_path, f"{user_name}_Test_{ts}.jpg"), test_img)
        cv2.imwrite(os.path.join(docs_path, f"{user_name}_Result_{ts}.jpg"), last_result)

        with open(os.path.join(docs_path, f"{user_name}_Report_{ts}.txt"), "w") as f:
            f.write(f"PCB Inspection Report\nProject: {user_name}\nMatch: {last_match:.2f}%\nMismatch: {last_mismatch:.2f}%")

        # Update UI with the full path
        status_label.config(text=f"📂 Saved to: {docs_path}", fg="blue", wraplength=1000)
        os.startfile(docs_path) # Automatically open the folder

    except Exception as e:
        status_label.config(text=f"❌ Error: {str(e)}", fg="red")

def clear():
    global ref_img, test_img, last_result
    ref_panel.config(image=""); test_panel.config(image=""); result_panel.config(image="")
    match_val_label.config(text="--%"); mismatch_val_label.config(text="--%")
    status_label.config(text="", fg="black"); save_entry.delete(0, tk.END)
    ref_img = test_img = last_result = None

def on_closing():
    if messagebox.askyesno("Exit Confirmation", "Do you really want to close PCB Inspection System?"):
        root.destroy()

# --- UI Setup ---
root = tk.Tk()
root.title("pcb inspection system version2") # Lowercase as requested
root.geometry("1200x850")
root.protocol("WM_DELETE_WINDOW", on_closing)

main = tk.Frame(root, bd=2, relief="groove", padx=20, pady=20)
main.place(relx=0.5, rely=0.5, anchor="center", width=1150, height=800)

img_frame = tk.Frame(main)
img_frame.grid(row=0, column=0, columnspan=3)

for title, col, cmd, panel_var in [("Reference", 0, load_ref, 'ref_panel'), 
                                   ("Test", 1, load_test, 'test_panel'), 
                                   ("Result", 2, None, 'result_panel')]:
    box = tk.LabelFrame(img_frame, text=title, font=("Arial", 12, "bold"))
    box.grid(row=0, column=col, padx=10, pady=10)
    box.config(width=350, height=500); box.pack_propagate(False)
    panel = tk.Label(box, bg="black"); panel.pack(fill="both", expand=True, padx=10, pady=10)
    globals()[panel_var] = panel
    if cmd: tk.Button(box, text="Browse", command=cmd, bg="#2196F3", fg="white").pack(pady=5)
    else:
        stats_frame = tk.Frame(box); stats_frame.pack(fill="x", side="bottom", pady=10)
        m_frame = tk.Frame(stats_frame); m_frame.pack(side="left", expand=True)
        tk.Label(m_frame, text="Match:", font=("Arial", 11, "bold"), fg="blue").pack(side="left")
        match_val_label = tk.Label(m_frame, text="--%", font=("Arial", 11, "bold"), fg="green")
        match_val_label.pack(side="left")
        mm_frame = tk.Frame(stats_frame); mm_frame.pack(side="right", expand=True)
        tk.Label(mm_frame, text="Mismatch:", font=("Arial", 11, "bold"), fg="blue").pack(side="left")
        mismatch_val_label = tk.Label(mm_frame, text="--%", font=("Arial", 11, "bold"), fg="red")
        mismatch_val_label.pack(side="left")

tk.Button(main, text="🔍 Compare", font=("Arial", 12, "bold"), command=process, bg="#4CAF50", fg="white", width=20).grid(row=1, column=0, columnspan=3, pady=15)

save_frame = tk.Frame(main); save_frame.grid(row=2, column=0, columnspan=3, pady=5)
tk.Label(save_frame, text="💾 Save Project As:", font=("Arial", 11, "bold")).pack(side="left", padx=5)
save_entry = tk.Entry(save_frame, width=25); save_entry.pack(side="left", padx=8)
tk.Button(save_frame, text="Save Results", command=save_custom, bg="#2196F3", fg="white", width=15).pack(side="left")

status_label = tk.Label(main, text="", font=("Arial", 10, "bold"), bg="#F0F0F0", height=2)
status_label.grid(row=3, column=0, columnspan=3, pady=10, sticky="ew")

btn_frame = tk.Frame(main); btn_frame.grid(row=4, column=0, columnspan=3, pady=10)
tk.Button(btn_frame, text="🗑️ Clear All", command=clear, bg="#FF9800", fg="white", width=15).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="❌ Close", command=on_closing, bg="#f44336", fg="white", width=15).grid(row=0, column=1, padx=10)

root.mainloop()