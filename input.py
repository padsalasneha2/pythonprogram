import tkinter as tk
from tkinter import messagebox, ttk


class ProfileApp:
	def __init__(self, root):
		self.root = root
		self.root.title("Personal Profile")
		self.root.geometry("1050x720")
		self.root.minsize(850, 650)
		self.root.configure(bg="#f4f7fb")

		self.fields = {}
		self._build_styles()
		self._build_ui()

	def _build_styles(self):
		style = ttk.Style()
		style.theme_use("clam")
		style.configure("Card.TFrame", background="#ffffff")
		style.configure("Title.TLabel", background="#ffffff", foreground="#172033", font=("Segoe UI", 25, "bold"))
		style.configure("Subtitle.TLabel", background="#ffffff", foreground="#687386", font=("Segoe UI", 10))
		style.configure("Field.TLabel", background="#ffffff", foreground="#364152", font=("Segoe UI", 10, "bold"))
		style.configure("Profile.TEntry", padding=10, font=("Segoe UI", 11))
		style.configure("Primary.TButton", background="#2563eb", foreground="#ffffff", padding=(16, 10), font=("Segoe UI", 10, "bold"))
		style.map("Primary.TButton", background=[("active", "#1d4ed8")])
		style.configure("Secondary.TButton", background="#e8eef8", foreground="#334155", padding=(16, 10), font=("Segoe UI", 10, "bold"))

	def _build_ui(self):
		header = tk.Frame(self.root, bg="#2563eb", height=150)
		header.pack(fill="x")
		header.pack_propagate(False)
		tk.Label(header, text="PROFILE BUILDER", bg="#2563eb", fg="#bfdbfe", font=("Segoe UI", 10, "bold")).pack(anchor="w", padx=42, pady=(26, 4))
		tk.Label(header, text="Create your introduction", bg="#2563eb", fg="#ffffff", font=("Segoe UI", 23, "bold")).pack(anchor="w", padx=40)
		tk.Label(header, text="Fill in the details below to generate your profile card.", bg="#2563eb", fg="#dbeafe", font=("Segoe UI", 10)).pack(anchor="w", padx=42, pady=(3, 0))

		main = tk.Frame(self.root, bg="#f4f7fb")
		main.pack(fill="both", expand=True, padx=28, pady=24)
		main.columnconfigure(0, weight=3)
		main.columnconfigure(1, weight=2)
		main.rowconfigure(0, weight=1)

		card = ttk.Frame(main, style="Card.TFrame", padding=28)
		card.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
		tk.Label(card, text="Personal details", style="Title.TLabel").pack(anchor="w")
		tk.Label(card, text="Tell us a little about yourself.", style="Subtitle.TLabel").pack(anchor="w", pady=(4, 24))

		field_data = [("Full name", "name", "e.g. Aanya Sharma"), ("Age", "age", "e.g. 21"), ("City", "city", "e.g. Jaipur"), ("Favorite hobby", "hobby", "e.g. Photography"), ("Programming language", "language", "e.g. Python")]
		for label, key, placeholder in field_data:
			ttk.Label(card, text=label, style="Field.TLabel").pack(anchor="w", pady=(0, 6))
			entry = ttk.Entry(card, style="Profile.TEntry")
			entry.insert(0, placeholder)
			entry.configure(foreground="#9aa5b5")
			entry.bind("<FocusIn>", lambda event, item=entry, hint=placeholder: self._clear_placeholder(item, hint))
			entry.bind("<FocusOut>", lambda event, item=entry, hint=placeholder: self._restore_placeholder(item, hint))
			entry.pack(fill="x", pady=(0, 14))
			self.fields[key] = entry

		actions = tk.Frame(card, bg="#ffffff")
		actions.pack(fill="x", pady=(8, 0))
		ttk.Button(actions, text="Clear", style="Secondary.TButton", command=self.clear_form).pack(side="left")
		ttk.Button(actions, text="Generate profile", style="Primary.TButton", command=self.show_profile).pack(side="right")

		self.result = tk.Label(card, text="Your profile preview will appear here", bg="#f8fafc", fg="#94a3b8", font=("Segoe UI", 10), justify="left", anchor="nw", padx=18, pady=16)
		self.result.pack(fill="x", pady=(24, 0))

		preview = tk.Frame(main, bg="#172033", padx=24, pady=24)
		preview.grid(row=0, column=1, sticky="nsew", padx=(12, 0))
		tk.Label(preview, text="LIVE PREVIEW", background="#172033", foreground="#93c5fd", font=("Segoe UI", 10, "bold")).pack(anchor="w")
		tk.Label(preview, text="Your profile card", background="#172033", foreground="#ffffff", font=("Segoe UI", 22, "bold")).pack(anchor="w", pady=(5, 24))
		self.result = tk.Label(preview, text="Fill in your details\nand click Generate profile", bg="#24324a", fg="#a9b8ce", font=("Segoe UI", 12), justify="left", anchor="nw", padx=20, pady=20, wraplength=300)
		self.result.pack(fill="both", expand=True)

		self.root.bind("<Return>", lambda event: self.show_profile())

	@staticmethod
	def _clear_placeholder(entry, hint):
		if entry.get() == hint:
			entry.delete(0, tk.END)
			entry.configure(foreground="#172033")

	@staticmethod
	def _restore_placeholder(entry, hint):
		if not entry.get():
			entry.insert(0, hint)
			entry.configure(foreground="#9aa5b5")

	def clear_form(self):
		for entry in self.fields.values():
			entry.delete(0, tk.END)
		for key, entry in self.fields.items():
			hints = {"name": "e.g. Aanya Sharma", "age": "e.g. 21", "city": "e.g. Jaipur", "hobby": "e.g. Photography", "language": "e.g. Python"}
			entry.insert(0, hints[key])
			entry.configure(foreground="#9aa5b5")

	def show_profile(self):
		values = {key: entry.get() for key, entry in self.fields.items()}
		hints = {"name": "e.g. Aanya Sharma", "age": "e.g. 21", "city": "e.g. Jaipur", "hobby": "e.g. Photography", "language": "e.g. Python"}
		if any(not value.strip() or value == hints[key] for key, value in values.items()):
			messagebox.showwarning("Missing details", "Please fill in all the fields first.")
			return
		if not values["age"].isdigit():
			messagebox.showerror("Invalid age", "Age should contain numbers only.")
			return
		self.result.configure(
			text=(
				f"{values['name']}\n\n"
				f"AGE\n{values['age']} years\n\n"
				f"CITY\n{values['city']}\n\n"
				f"HOBBY\n{values['hobby']}\n\n"
				f"LANGUAGE\n{values['language']}"
			),
			bg="#eff6ff",
			fg="#172033",
			font=("Segoe UI", 12, "bold"),
		)


if __name__ == "__main__":
	app_root = tk.Tk()
	ProfileApp(app_root)
	app_root.mainloop()