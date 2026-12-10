import os
import sys
import webbrowser
from pathlib import Path
import subprocess
from PIL import Image
import customtkinter as ctk
from tkinter import messagebox

JOIN_URL = "https://cfx.re/join/el5kjb"
APP_NAME = "Double Heart City Launcher"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


def app_location() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def resource_path(relative_path: str) -> Path:
    """Resolve bundled assets both in development and in a PyInstaller build."""
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base / relative_path


def find_fivem_folder():
    local = os.environ.get("LOCALAPPDATA")
    candidates = []
    if local:
        candidates += [
            Path(local) / "FiveM" / "FiveM.app",
            Path(local) / "FiveM",
        ]
    for path in candidates:
        if path.exists():
            return path
    return None


class Launcher(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(APP_NAME)
        self.geometry("620x500")
        self.resizable(False, False)
        self.configure(fg_color="#100d10")
        icon_path = resource_path("assets/double_heart.ico")
        if icon_path.exists():
            try:
                # Set both the default Tk icon and this window's icon.
                self.iconbitmap(default=str(icon_path))
                self.iconbitmap(str(icon_path))
            except Exception:
                pass

        # Center the window.
        self.update_idletasks()
        x = (self.winfo_screenwidth() - 620) // 2
        y = (self.winfo_screenheight() - 500) // 2
        self.geometry(f"620x500+{x}+{y}")

        shell = ctk.CTkFrame(
            self, fg_color="#191318", corner_radius=28,
            border_width=1, border_color="#49313a"
        )
        shell.pack(fill="both", expand=True, padx=18, pady=18)

        top = ctk.CTkFrame(shell, fg_color="transparent")
        top.pack(fill="x", padx=30, pady=(28, 8))

        emblem = ctk.CTkFrame(
            top, width=78, height=78, corner_radius=20,
            fg_color="#2a1822", border_width=1, border_color="#a87954"
        )
        emblem.pack(side="left")
        emblem.pack_propagate(False)
        logo_path = resource_path("assets/double_heart_logo.png")
        if logo_path.exists():
            logo_image = ctk.CTkImage(
                light_image=Image.open(logo_path),
                dark_image=Image.open(logo_path),
                size=(70, 70)
            )
            self.logo_image = logo_image  # Keep a reference so Tk does not release it.
            ctk.CTkLabel(emblem, text="", image=logo_image).pack(expand=True)
        else:
            ctk.CTkLabel(
                emblem, text="DH", font=ctk.CTkFont("Georgia", 25, "bold"),
                text_color="#e8c89b"
            ).pack(expand=True)

        title_area = ctk.CTkFrame(top, fg_color="transparent")
        title_area.pack(side="left", padx=16, fill="y")
        ctk.CTkLabel(
            title_area, text="DOUBLE HEART CITY",
            font=ctk.CTkFont("Arial", 22, "bold"),
            text_color="#f1e6dc"
        ).pack(anchor="w", pady=(5, 0))
        ctk.CTkLabel(
            title_area, text="ROLEPLAY  •  OFFICIAL LAUNCHER",
            font=ctk.CTkFont("Arial", 10, "bold"),
            text_color="#b68b72"
        ).pack(anchor="w", pady=(4, 0))

        ctk.CTkFrame(shell, height=1, fg_color="#3a2931").pack(
            fill="x", padx=30, pady=(18, 22)
        )

        ctk.CTkLabel(
            shell, text="準備好回到雙心市了嗎？",
            font=ctk.CTkFont("Microsoft JhengHei UI", 21, "bold"),
            text_color="#f3e9e2"
        ).pack(pady=(0, 8))
        ctk.CTkLabel(
            shell, text="點擊下方按鈕，立即開啟 FiveM 連線頁面。",
            font=ctk.CTkFont("Microsoft JhengHei UI", 12),
            text_color="#b8a8ad"
        ).pack(pady=(0, 24))

        self.join_btn = ctk.CTkButton(
            shell, text="進入雙心市", height=58, corner_radius=18,
            fg_color="#8d3c4d", hover_color="#a94b5e",
            text_color="#fff7f0",
            font=ctk.CTkFont("Microsoft JhengHei UI", 17, "bold"),
            command=self.join_server
        )
        self.join_btn.pack(fill="x", padx=52, pady=(0, 22))

        tools = ctk.CTkFrame(shell, fg_color="transparent")
        tools.pack(fill="x", padx=52, pady=(0, 8))
        tools.grid_columnconfigure((0, 1), weight=1)

        ctk.CTkButton(
            tools, text="開啟 FiveM 資料夾", height=43, corner_radius=14,
            fg_color="#30242c", hover_color="#49313e",
            border_width=1, border_color="#6d4b57",
            text_color="#e9d8ce",
            font=ctk.CTkFont("Microsoft JhengHei UI", 12, "bold"),
            command=self.open_fivem_folder
        ).grid(row=0, column=0, sticky="ew", padx=(0, 7))

        ctk.CTkButton(
            tools, text="開啟啟動器位置", height=43, corner_radius=14,
            fg_color="#30242c", hover_color="#49313e",
            border_width=1, border_color="#6d4b57",
            text_color="#e9d8ce",
            font=ctk.CTkFont("Microsoft JhengHei UI", 12, "bold"),
            command=self.open_launcher_location
        ).grid(row=0, column=1, sticky="ew", padx=(7, 0))

        ctk.CTkLabel(
            shell, text="DOUBLE HEART CITY  |  ROLEPLAY COMMUNITY",
            font=ctk.CTkFont("Arial", 9, "bold"),
            text_color="#806a73"
        ).pack(side="bottom", pady=(0, 18))

    def join_server(self):
        try:
            webbrowser.open(JOIN_URL, new=2)
        except Exception as exc:
            messagebox.showerror("開啟失敗", f"無法開啟連線頁面：\n{exc}")

    def open_fivem_folder(self):
        folder = find_fivem_folder()
        if not folder:
            messagebox.showwarning(
                "找不到 FiveM 資料夾",
                "找不到預設 FiveM 安裝位置。\n"
                "如果你將 FiveM 安裝在其他位置，請先確認安裝資料夾。"
            )
            return
        try:
            os.startfile(str(folder))
        except Exception as exc:
            messagebox.showerror("開啟失敗", f"無法開啟資料夾：\n{exc}")

    def open_launcher_location(self):
        try:
            os.startfile(str(app_location()))
        except Exception as exc:
            messagebox.showerror("開啟失敗", f"無法開啟啟動器位置：\n{exc}")


if __name__ == "__main__":
    Launcher().mainloop()
