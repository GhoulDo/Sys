#!/usr/bin/env python3
"""
HACKER OS - Sistema Operativo Simulado con Temática Hacker/OSINT
Desarrollado para clase de Diseño Gráfico de Interfaces
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import random
import math
from datetime import datetime
import os
import sys

class HackerOS:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("HACKER OS v2.0.1")
        self.root.geometry("1920x1080")
        self.root.configure(bg='#000000')
        self.root.attributes('-fullscreen', True)
        self.root.overrideredirect(True)
        
        # Configuración de colores hacker
        self.colors = {
            'bg': '#000000',
            'terminal_green': '#00ff00',
            'matrix_green': '#00ff41',
            'red': '#ff0000',
            'orange': '#ff6600',
            'blue': '#0099ff',
            'purple': '#9900ff',
            'yellow': '#ffff00',
            'white': '#ffffff',
            'dark_green': '#003300',
            'panel_bg': '#001100',
            'border': '#00ff00'
        }
        
        self.windows = []
        self.current_user = "HACKER_ANONYMOUS"
        self.system_status = "ONLINE"
        
        self.setup_ui()
        self.start_system_effects()
        
    def setup_ui(self):
        """Configura la interfaz principal del sistema"""
        # Frame principal
        self.main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Barra superior
        self.create_top_bar()
        
        # Escritorio principal
        self.create_desktop()
        
        # Barra de tareas
        self.create_taskbar()
        
        # Menú de inicio
        self.create_start_menu()
        
    def create_top_bar(self):
        """Crea la barra superior con información del sistema"""
        top_frame = tk.Frame(self.main_frame, bg=self.colors['panel_bg'], height=40)
        top_frame.pack(fill=tk.X, side=tk.TOP)
        top_frame.pack_propagate(False)
        
        # Logo del sistema
        logo_label = tk.Label(top_frame, text="[HACKER_OS]", 
                            font=("Courier", 14, "bold"), 
                            fg=self.colors['terminal_green'], 
                            bg=self.colors['panel_bg'])
        logo_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Información del sistema
        info_frame = tk.Frame(top_frame, bg=self.colors['panel_bg'])
        info_frame.pack(side=tk.RIGHT, padx=10)
        
        self.status_label = tk.Label(info_frame, text=f"STATUS: {self.system_status}", 
                                   font=("Courier", 10), 
                                   fg=self.colors['red'], 
                                   bg=self.colors['panel_bg'])
        self.status_label.pack(side=tk.RIGHT, padx=5)
        
        self.time_label = tk.Label(info_frame, text="", 
                                 font=("Courier", 10), 
                                 fg=self.colors['terminal_green'], 
                                 bg=self.colors['panel_bg'])
        self.time_label.pack(side=tk.RIGHT, padx=5)
        
        self.user_label = tk.Label(info_frame, text=f"USER: {self.current_user}", 
                                 font=("Courier", 10), 
                                 fg=self.colors['blue'], 
                                 bg=self.colors['panel_bg'])
        self.user_label.pack(side=tk.RIGHT, padx=5)
        
    def create_desktop(self):
        """Crea el escritorio principal con iconos"""
        self.desktop_frame = tk.Frame(self.main_frame, bg=self.colors['bg'])
        self.desktop_frame.pack(fill=tk.BOTH, expand=True)
        
        # Fondo con patrón de terminal
        self.create_terminal_background()
        
        # Iconos del escritorio
        self.create_desktop_icons()
        
    def create_terminal_background(self):
        """Crea un fondo con efecto de terminal"""
        self.terminal_canvas = tk.Canvas(self.desktop_frame, 
                                       bg=self.colors['bg'], 
                                       highlightthickness=0)
        self.terminal_canvas.pack(fill=tk.BOTH, expand=True)
        
        # Dibujar líneas de terminal
        self.draw_terminal_lines()
        
    def draw_terminal_lines(self):
        """Dibuja líneas de terminal en el fondo"""
        width = self.terminal_canvas.winfo_reqwidth()
        height = self.terminal_canvas.winfo_reqheight()
        
        if width > 1 and height > 1:
            self.terminal_canvas.delete("terminal_lines")
            
            # Líneas horizontales
            for i in range(0, int(height), 20):
                self.terminal_canvas.create_line(0, i, width, i, 
                                               fill=self.colors['dark_green'], 
                                               width=1, 
                                               tags="terminal_lines")
            
            # Líneas verticales
            for i in range(0, int(width), 20):
                self.terminal_canvas.create_line(i, 0, i, height, 
                                               fill=self.colors['dark_green'], 
                                               width=1, 
                                               tags="terminal_lines")
    
    def create_desktop_icons(self):
        """Crea los iconos del escritorio"""
        icons = [
            ("OSINT Tools", self.open_osint_tools, "#00ff00"),
            ("Network Scanner", self.open_network_scanner, "#ff0000"),
            ("Social Media Tracker", self.open_social_tracker, "#0099ff"),
            ("Data Analyzer", self.open_data_analyzer, "#ff6600"),
            ("Encryption Suite", self.open_encryption_suite, "#9900ff"),
            ("Terminal", self.open_terminal, "#ffff00"),
            ("File Manager", self.open_file_manager, "#ffffff"),
            ("Settings", self.open_settings, "#00ff41")
        ]
        
        for i, (name, command, color) in enumerate(icons):
            icon_frame = tk.Frame(self.desktop_frame, bg=self.colors['bg'])
            icon_frame.place(x=50 + (i % 4) * 200, y=100 + (i // 4) * 150)
            
            # Icono
            icon_canvas = tk.Canvas(icon_frame, width=80, height=80, 
                                  bg=self.colors['bg'], highlightthickness=0)
            icon_canvas.pack()
            
            # Dibujar icono
            icon_canvas.create_rectangle(10, 10, 70, 70, 
                                       outline=color, width=3, fill="")
            icon_canvas.create_text(40, 40, text="[ ]", 
                                  font=("Courier", 20), fill=color)
            
            # Etiqueta
            label = tk.Label(icon_frame, text=name, 
                           font=("Courier", 10), 
                           fg=color, bg=self.colors['bg'])
            label.pack(pady=5)
            
            # Eventos
            icon_canvas.bind("<Button-1>", lambda e, cmd=command: cmd())
            label.bind("<Button-1>", lambda e, cmd=command: cmd())
    
    def create_taskbar(self):
        """Crea la barra de tareas"""
        self.taskbar = tk.Frame(self.main_frame, bg=self.colors['panel_bg'], height=50)
        self.taskbar.pack(fill=tk.X, side=tk.BOTTOM)
        self.taskbar.pack_propagate(False)
        
        # Botón de inicio
        start_btn = tk.Button(self.taskbar, text="[START]", 
                            font=("Courier", 12, "bold"),
                            fg=self.colors['terminal_green'], 
                            bg=self.colors['panel_bg'],
                            relief=tk.RAISED, bd=2,
                            command=self.toggle_start_menu)
        start_btn.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Área de ventanas abiertas
        self.window_area = tk.Frame(self.taskbar, bg=self.colors['panel_bg'])
        self.window_area.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        
        # Información del sistema
        self.sys_info = tk.Label(self.taskbar, text="SYSTEM: ONLINE | CPU: 99% | RAM: 8GB", 
                               font=("Courier", 9), 
                               fg=self.colors['yellow'], 
                               bg=self.colors['panel_bg'])
        self.sys_info.pack(side=tk.RIGHT, padx=10)
    
    def create_start_menu(self):
        """Crea el menú de inicio"""
        self.start_menu = tk.Frame(self.main_frame, bg=self.colors['panel_bg'], 
                                 width=300, height=400)
        self.start_menu.place(x=10, y=50)
        self.start_menu.pack_propagate(False)
        self.start_menu.place_forget()
        
        # Título del menú
        title_label = tk.Label(self.start_menu, text="HACKER OS MENU", 
                             font=("Courier", 14, "bold"), 
                             fg=self.colors['terminal_green'], 
                             bg=self.colors['panel_bg'])
        title_label.pack(pady=10)
        
        # Opciones del menú
        menu_options = [
            "OSINT Investigation Suite",
            "Network Penetration Tools", 
            "Social Media Intelligence",
            "Data Mining & Analysis",
            "Encryption & Security",
            "System Administration",
            "Logout",
            "Shutdown"
        ]
        
        for option in menu_options:
            btn = tk.Button(self.start_menu, text=f"[{option}]", 
                          font=("Courier", 10),
                          fg=self.colors['white'], 
                          bg=self.colors['panel_bg'],
                          relief=tk.FLAT, anchor=tk.W,
                          command=lambda opt=option: self.handle_menu_option(opt))
            btn.pack(fill=tk.X, padx=10, pady=2)
    
    def toggle_start_menu(self):
        """Alterna la visibilidad del menú de inicio"""
        if self.start_menu.winfo_viewable():
            self.start_menu.place_forget()
        else:
            self.start_menu.place(x=10, y=50)
    
    def handle_menu_option(self, option):
        """Maneja las opciones del menú"""
        self.start_menu.place_forget()
        
        if option == "OSINT Investigation Suite":
            self.open_osint_tools()
        elif option == "Network Penetration Tools":
            self.open_network_scanner()
        elif option == "Social Media Intelligence":
            self.open_social_tracker()
        elif option == "Data Mining & Analysis":
            self.open_data_analyzer()
        elif option == "Encryption & Security":
            self.open_encryption_suite()
        elif option == "System Administration":
            self.open_settings()
        elif option == "Logout":
            self.logout()
        elif option == "Shutdown":
            self.shutdown()
    
    def create_window(self, title, width=800, height=600, content_func=None):
        """Crea una nueva ventana"""
        window = tk.Toplevel(self.root)
        window.title(title)
        window.geometry(f"{width}x{height}")
        window.configure(bg=self.colors['bg'])
        
        # Decoración de la ventana
        title_bar = tk.Frame(window, bg=self.colors['panel_bg'], height=30)
        title_bar.pack(fill=tk.X)
        title_bar.pack_propagate(False)
        
        # Título
        title_label = tk.Label(title_bar, text=f"[{title}]", 
                             font=("Courier", 10, "bold"), 
                             fg=self.colors['terminal_green'], 
                             bg=self.colors['panel_bg'])
        title_label.pack(side=tk.LEFT, padx=10, pady=5)
        
        # Botones de control
        control_frame = tk.Frame(title_bar, bg=self.colors['panel_bg'])
        control_frame.pack(side=tk.RIGHT, padx=5)
        
        close_btn = tk.Button(control_frame, text="[X]", 
                            font=("Courier", 8),
                            fg=self.colors['red'], 
                            bg=self.colors['panel_bg'],
                            relief=tk.FLAT,
                            command=window.destroy)
        close_btn.pack(side=tk.RIGHT, padx=2)
        
        # Contenido de la ventana
        if content_func:
            content_func(window)
        
        self.windows.append(window)
        return window
    
    def open_osint_tools(self):
        """Abre la aplicación de herramientas OSINT"""
        def create_osint_content(parent):
            # Frame principal
            main_frame = tk.Frame(parent, bg=self.colors['bg'])
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Título
            title = tk.Label(main_frame, text="OSINT INVESTIGATION SUITE", 
                           font=("Courier", 16, "bold"), 
                           fg=self.colors['terminal_green'], 
                           bg=self.colors['bg'])
            title.pack(pady=10)
            
            # Panel de herramientas
            tools_frame = tk.Frame(main_frame, bg=self.colors['panel_bg'], 
                                 relief=tk.RAISED, bd=2)
            tools_frame.pack(fill=tk.BOTH, expand=True, pady=10)
            
            # Lista de herramientas
            tools = [
                "Social Media Profiler",
                "Email Address Tracker", 
                "Phone Number Analyzer",
                "IP Address Geolocator",
                "Domain Information Gatherer",
                "Image Metadata Extractor",
                "Username Search Engine",
                "Public Records Database"
            ]
            
            for i, tool in enumerate(tools):
                tool_frame = tk.Frame(tools_frame, bg=self.colors['panel_bg'])
                tool_frame.pack(fill=tk.X, padx=10, pady=2)
                
                tool_btn = tk.Button(tool_frame, text=f"[{tool}]", 
                                   font=("Courier", 10),
                                   fg=self.colors['white'], 
                                   bg=self.colors['panel_bg'],
                                   relief=tk.FLAT, anchor=tk.W,
                                   command=lambda t=tool: self.simulate_tool_execution(t))
                tool_btn.pack(fill=tk.X, padx=5, pady=2)
            
            # Terminal de salida
            output_frame = tk.Frame(main_frame, bg=self.colors['bg'])
            output_frame.pack(fill=tk.X, pady=10)
            
            output_label = tk.Label(output_frame, text="OUTPUT TERMINAL:", 
                                  font=("Courier", 10, "bold"), 
                                  fg=self.colors['yellow'], 
                                  bg=self.colors['bg'])
            output_label.pack(anchor=tk.W)
            
            self.output_text = tk.Text(output_frame, height=8, 
                                     font=("Courier", 9),
                                     fg=self.colors['terminal_green'], 
                                     bg=self.colors['dark_green'],
                                     insertbackground=self.colors['terminal_green'])
            self.output_text.pack(fill=tk.X)
            
            # Scrollbar
            scrollbar = tk.Scrollbar(output_frame, orient=tk.VERTICAL, 
                                   command=self.output_text.yview)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            self.output_text.config(yscrollcommand=scrollbar.set)
        
        self.create_window("OSINT Tools", 900, 700, create_osint_content)
    
    def open_network_scanner(self):
        """Abre la aplicación de escaneo de red"""
        def create_network_content(parent):
            main_frame = tk.Frame(parent, bg=self.colors['bg'])
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            title = tk.Label(main_frame, text="NETWORK PENETRATION SCANNER", 
                           font=("Courier", 16, "bold"), 
                           fg=self.colors['red'], 
                           bg=self.colors['bg'])
            title.pack(pady=10)
            
            # Panel de configuración
            config_frame = tk.Frame(main_frame, bg=self.colors['panel_bg'], 
                                  relief=tk.RAISED, bd=2)
            config_frame.pack(fill=tk.X, pady=10)
            
            tk.Label(config_frame, text="TARGET IP RANGE:", 
                   font=("Courier", 10, "bold"), 
                   fg=self.colors['white'], 
                   bg=self.colors['panel_bg']).pack(anchor=tk.W, padx=10, pady=5)
            
            ip_frame = tk.Frame(config_frame, bg=self.colors['panel_bg'])
            ip_frame.pack(fill=tk.X, padx=10, pady=5)
            
            self.ip_entry = tk.Entry(ip_frame, font=("Courier", 10),
                                   fg=self.colors['white'], 
                                   bg=self.colors['dark_green'],
                                   insertbackground=self.colors['white'])
            self.ip_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
            self.ip_entry.insert(0, "192.168.1.1-254")
            
            scan_btn = tk.Button(ip_frame, text="[SCAN]", 
                               font=("Courier", 10, "bold"),
                               fg=self.colors['red'], 
                               bg=self.colors['panel_bg'],
                               command=self.simulate_network_scan)
            scan_btn.pack(side=tk.RIGHT, padx=5)
            
            # Resultados
            results_frame = tk.Frame(main_frame, bg=self.colors['panel_bg'], 
                                   relief=tk.RAISED, bd=2)
            results_frame.pack(fill=tk.BOTH, expand=True, pady=10)
            
            tk.Label(results_frame, text="SCAN RESULTS:", 
                   font=("Courier", 10, "bold"), 
                   fg=self.colors['yellow'], 
                   bg=self.colors['panel_bg']).pack(anchor=tk.W, padx=10, pady=5)
            
            self.scan_results = tk.Text(results_frame, 
                                      font=("Courier", 9),
                                      fg=self.colors['terminal_green'], 
                                      bg=self.colors['dark_green'],
                                      insertbackground=self.colors['terminal_green'])
            self.scan_results.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.create_window("Network Scanner", 800, 600, create_network_content)
    
    def open_social_tracker(self):
        """Abre la aplicación de rastreo de redes sociales"""
        def create_social_content(parent):
            main_frame = tk.Frame(parent, bg=self.colors['bg'])
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            title = tk.Label(main_frame, text="SOCIAL MEDIA INTELLIGENCE", 
                           font=("Courier", 16, "bold"), 
                           fg=self.colors['blue'], 
                           bg=self.colors['bg'])
            title.pack(pady=10)
            
            # Panel de búsqueda
            search_frame = tk.Frame(main_frame, bg=self.colors['panel_bg'], 
                                  relief=tk.RAISED, bd=2)
            search_frame.pack(fill=tk.X, pady=10)
            
            tk.Label(search_frame, text="TARGET USERNAME:", 
                   font=("Courier", 10, "bold"), 
                   fg=self.colors['white'], 
                   bg=self.colors['panel_bg']).pack(anchor=tk.W, padx=10, pady=5)
            
            search_input_frame = tk.Frame(search_frame, bg=self.colors['panel_bg'])
            search_input_frame.pack(fill=tk.X, padx=10, pady=5)
            
            self.username_entry = tk.Entry(search_input_frame, font=("Courier", 10),
                                         fg=self.colors['white'], 
                                         bg=self.colors['dark_green'],
                                         insertbackground=self.colors['white'])
            self.username_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
            
            track_btn = tk.Button(search_input_frame, text="[TRACK]", 
                                font=("Courier", 10, "bold"),
                                fg=self.colors['blue'], 
                                bg=self.colors['panel_bg'],
                                command=self.simulate_social_tracking)
            track_btn.pack(side=tk.RIGHT, padx=5)
            
            # Plataformas
            platforms_frame = tk.Frame(main_frame, bg=self.colors['panel_bg'], 
                                     relief=tk.RAISED, bd=2)
            platforms_frame.pack(fill=tk.BOTH, expand=True, pady=10)
            
            tk.Label(platforms_frame, text="SOCIAL MEDIA PLATFORMS:", 
                   font=("Courier", 10, "bold"), 
                   fg=self.colors['yellow'], 
                   bg=self.colors['panel_bg']).pack(anchor=tk.W, padx=10, pady=5)
            
            platforms = [
                "Facebook", "Twitter", "Instagram", "LinkedIn", 
                "TikTok", "YouTube", "Reddit", "Telegram"
            ]
            
            for platform in platforms:
                platform_frame = tk.Frame(platforms_frame, bg=self.colors['panel_bg'])
                platform_frame.pack(fill=tk.X, padx=10, pady=2)
                
                platform_btn = tk.Button(platform_frame, text=f"[{platform}]", 
                                       font=("Courier", 10),
                                       fg=self.colors['white'], 
                                       bg=self.colors['panel_bg'],
                                       relief=tk.FLAT, anchor=tk.W,
                                       command=lambda p=platform: self.simulate_platform_search(p))
                platform_btn.pack(fill=tk.X, padx=5, pady=2)
        
        self.create_window("Social Tracker", 800, 600, create_social_content)
    
    def open_data_analyzer(self):
        """Abre la aplicación de análisis de datos"""
        def create_data_content(parent):
            main_frame = tk.Frame(parent, bg=self.colors['bg'])
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            title = tk.Label(main_frame, text="DATA MINING & ANALYSIS", 
                           font=("Courier", 16, "bold"), 
                           fg=self.colors['orange'], 
                           bg=self.colors['bg'])
            title.pack(pady=10)
            
            # Panel de análisis
            analysis_frame = tk.Frame(main_frame, bg=self.colors['panel_bg'], 
                                    relief=tk.RAISED, bd=2)
            analysis_frame.pack(fill=tk.BOTH, expand=True, pady=10)
            
            tk.Label(analysis_frame, text="DATA ANALYSIS MODULES:", 
                   font=("Courier", 10, "bold"), 
                   fg=self.colors['yellow'], 
                   bg=self.colors['panel_bg']).pack(anchor=tk.W, padx=10, pady=5)
            
            modules = [
                "Pattern Recognition Engine",
                "Behavioral Analysis System", 
                "Geographic Data Mapper",
                "Temporal Correlation Analyzer",
                "Network Graph Builder",
                "Statistical Profiler",
                "Anomaly Detection System",
                "Predictive Modeling Engine"
            ]
            
            for module in modules:
                module_frame = tk.Frame(analysis_frame, bg=self.colors['panel_bg'])
                module_frame.pack(fill=tk.X, padx=10, pady=2)
                
                module_btn = tk.Button(module_frame, text=f"[{module}]", 
                                     font=("Courier", 10),
                                     fg=self.colors['white'], 
                                     bg=self.colors['panel_bg'],
                                     relief=tk.FLAT, anchor=tk.W,
                                     command=lambda m=module: self.simulate_data_analysis(m))
                module_btn.pack(fill=tk.X, padx=5, pady=2)
        
        self.create_window("Data Analyzer", 800, 600, create_data_content)
    
    def open_encryption_suite(self):
        """Abre la suite de encriptación"""
        def create_encryption_content(parent):
            main_frame = tk.Frame(parent, bg=self.colors['bg'])
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            title = tk.Label(main_frame, text="ENCRYPTION & SECURITY SUITE", 
                           font=("Courier", 16, "bold"), 
                           fg=self.colors['purple'], 
                           bg=self.colors['bg'])
            title.pack(pady=10)
            
            # Panel de herramientas
            tools_frame = tk.Frame(main_frame, bg=self.colors['panel_bg'], 
                                 relief=tk.RAISED, bd=2)
            tools_frame.pack(fill=tk.BOTH, expand=True, pady=10)
            
            tk.Label(tools_frame, text="SECURITY TOOLS:", 
                   font=("Courier", 10, "bold"), 
                   fg=self.colors['yellow'], 
                   bg=self.colors['panel_bg']).pack(anchor=tk.W, padx=10, pady=5)
            
            tools = [
                "AES-256 Encryption",
                "RSA Key Generator", 
                "Hash Calculator",
                "Digital Signature Creator",
                "Steganography Tool",
                "VPN Configuration",
                "Firewall Manager",
                "Security Audit Scanner"
            ]
            
            for tool in tools:
                tool_frame = tk.Frame(tools_frame, bg=self.colors['panel_bg'])
                tool_frame.pack(fill=tk.X, padx=10, pady=2)
                
                tool_btn = tk.Button(tool_frame, text=f"[{tool}]", 
                                   font=("Courier", 10),
                                   fg=self.colors['white'], 
                                   bg=self.colors['panel_bg'],
                                   relief=tk.FLAT, anchor=tk.W,
                                   command=lambda t=tool: self.simulate_encryption_tool(t))
                tool_btn.pack(fill=tk.X, padx=5, pady=2)
        
        self.create_window("Encryption Suite", 800, 600, create_encryption_content)
    
    def open_terminal(self):
        """Abre la terminal"""
        def create_terminal_content(parent):
            main_frame = tk.Frame(parent, bg=self.colors['bg'])
            main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
            
            # Terminal
            self.terminal = tk.Text(main_frame, 
                                  font=("Courier", 10),
                                  fg=self.colors['terminal_green'], 
                                  bg=self.colors['dark_green'],
                                  insertbackground=self.colors['terminal_green'],
                                  wrap=tk.WORD)
            self.terminal.pack(fill=tk.BOTH, expand=True)
            
            # Scrollbar
            scrollbar = tk.Scrollbar(main_frame, orient=tk.VERTICAL, 
                                   command=self.terminal.yview)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            self.terminal.config(yscrollcommand=scrollbar.set)
            
            # Inicializar terminal
            self.init_terminal()
        
        self.create_window("Terminal", 800, 500, create_terminal_content)
    
    def open_file_manager(self):
        """Abre el administrador de archivos"""
        def create_file_manager_content(parent):
            main_frame = tk.Frame(parent, bg=self.colors['bg'])
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            title = tk.Label(main_frame, text="FILE MANAGER", 
                           font=("Courier", 16, "bold"), 
                           fg=self.colors['white'], 
                           bg=self.colors['bg'])
            title.pack(pady=10)
            
            # Panel de archivos
            files_frame = tk.Frame(main_frame, bg=self.colors['panel_bg'], 
                                 relief=tk.RAISED, bd=2)
            files_frame.pack(fill=tk.BOTH, expand=True, pady=10)
            
            # Lista de archivos
            self.file_listbox = tk.Listbox(files_frame, 
                                         font=("Courier", 10),
                                         fg=self.colors['white'], 
                                         bg=self.colors['dark_green'],
                                         selectbackground=self.colors['terminal_green'])
            self.file_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Simular archivos del sistema
            files = [
                "system_logs.txt",
                "network_config.conf", 
                "encrypted_data.bin",
                "osint_results.json",
                "target_profiles.db",
                "scan_reports.xml",
                "encryption_keys.pem",
                "social_media_data.csv"
            ]
            
            for file in files:
                self.file_listbox.insert(tk.END, f"[FILE] {file}")
        
        self.create_window("File Manager", 600, 400, create_file_manager_content)
    
    def open_settings(self):
        """Abre la configuración del sistema"""
        def create_settings_content(parent):
            main_frame = tk.Frame(parent, bg=self.colors['bg'])
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            title = tk.Label(main_frame, text="SYSTEM ADMINISTRATION", 
                           font=("Courier", 16, "bold"), 
                           fg=self.colors['yellow'], 
                           bg=self.colors['bg'])
            title.pack(pady=10)
            
            # Panel de configuración
            config_frame = tk.Frame(main_frame, bg=self.colors['panel_bg'], 
                                  relief=tk.RAISED, bd=2)
            config_frame.pack(fill=tk.BOTH, expand=True, pady=10)
            
            settings = [
                "User Profile Configuration",
                "Network Security Settings", 
                "OSINT Tool Preferences",
                "Data Storage Management",
                "Encryption Protocols",
                "System Monitoring",
                "Backup & Recovery",
                "Access Control Lists"
            ]
            
            for setting in settings:
                setting_frame = tk.Frame(config_frame, bg=self.colors['panel_bg'])
                setting_frame.pack(fill=tk.X, padx=10, pady=2)
                
                setting_btn = tk.Button(setting_frame, text=f"[{setting}]", 
                                      font=("Courier", 10),
                                      fg=self.colors['white'], 
                                      bg=self.colors['panel_bg'],
                                      relief=tk.FLAT, anchor=tk.W,
                                      command=lambda s=setting: self.simulate_setting_change(s))
                setting_btn.pack(fill=tk.X, padx=5, pady=2)
        
        self.create_window("Settings", 600, 500, create_settings_content)
    
    def simulate_tool_execution(self, tool_name):
        """Simula la ejecución de una herramienta OSINT"""
        if hasattr(self, 'output_text'):
            self.output_text.insert(tk.END, f"\n[EXECUTING] {tool_name}...\n")
            self.output_text.insert(tk.END, f"[STATUS] Scanning target databases...\n")
            self.output_text.insert(tk.END, f"[RESULT] Found 127 potential matches\n")
            self.output_text.insert(tk.END, f"[COMPLETE] {tool_name} finished successfully\n\n")
            self.output_text.see(tk.END)
    
    def simulate_network_scan(self):
        """Simula un escaneo de red"""
        if hasattr(self, 'scan_results'):
            self.scan_results.delete(1.0, tk.END)
            self.scan_results.insert(tk.END, "Starting network scan...\n")
            self.scan_results.insert(tk.END, "Scanning 192.168.1.1-254...\n\n")
            
            # Simular resultados
            for i in range(1, 20):
                ip = f"192.168.1.{i}"
                status = "ONLINE" if random.choice([True, False]) else "OFFLINE"
                port = random.randint(80, 8080)
                self.scan_results.insert(tk.END, f"{ip} - {status} - Port {port} OPEN\n")
            
            self.scan_results.insert(tk.END, "\nScan completed. 19 hosts found.\n")
    
    def simulate_social_tracking(self):
        """Simula el rastreo en redes sociales"""
        username = self.username_entry.get() if hasattr(self, 'username_entry') else "target_user"
        messagebox.showinfo("Social Tracking", f"Tracking user: {username}\n\nSearching across 8 platforms...\nFound 15 profiles\nAnalysis complete!")
    
    def simulate_platform_search(self, platform):
        """Simula búsqueda en una plataforma específica"""
        messagebox.showinfo("Platform Search", f"Searching {platform}...\n\nFound 3 profiles\n2 public posts\n1 connection found")
    
    def simulate_data_analysis(self, module):
        """Simula análisis de datos"""
        messagebox.showinfo("Data Analysis", f"Running {module}...\n\nProcessing 10,000 records\nPatterns identified: 47\nAnomalies detected: 3")
    
    def simulate_encryption_tool(self, tool):
        """Simula herramienta de encriptación"""
        messagebox.showinfo("Encryption Tool", f"Executing {tool}...\n\nKey generated: 256-bit\nEncryption complete\nFile secured")
    
    def simulate_setting_change(self, setting):
        """Simula cambio de configuración"""
        messagebox.showinfo("Settings", f"Modifying {setting}...\n\nConfiguration updated\nSystem restart required")
    
    def init_terminal(self):
        """Inicializa la terminal"""
        if hasattr(self, 'terminal'):
            self.terminal.insert(tk.END, "HACKER OS Terminal v2.0.1\n")
            self.terminal.insert(tk.END, "Copyright (c) 2024 Hacker Systems\n")
            self.terminal.insert(tk.END, "Type 'help' for available commands\n\n")
            self.terminal.insert(tk.END, f"{self.current_user}@hacker-os:~$ ")
    
    def start_system_effects(self):
        """Inicia los efectos visuales del sistema"""
        self.update_time()
        self.update_system_info()
        self.animate_terminal_lines()
    
    def update_time(self):
        """Actualiza la hora en la barra superior"""
        current_time = datetime.now().strftime("%H:%M:%S")
        if hasattr(self, 'time_label'):
            self.time_label.config(text=f"TIME: {current_time}")
        self.root.after(1000, self.update_time)
    
    def update_system_info(self):
        """Actualiza la información del sistema"""
        if hasattr(self, 'sys_info'):
            cpu = random.randint(85, 99)
            ram = random.randint(6, 8)
            self.sys_info.config(text=f"SYSTEM: ONLINE | CPU: {cpu}% | RAM: {ram}GB")
        self.root.after(2000, self.update_system_info)
    
    def animate_terminal_lines(self):
        """Anima las líneas del terminal de fondo"""
        if hasattr(self, 'terminal_canvas'):
            self.draw_terminal_lines()
        self.root.after(100, self.animate_terminal_lines)
    
    def logout(self):
        """Simula logout del sistema"""
        messagebox.showinfo("Logout", "Logging out of HACKER OS...\n\nSession terminated\nSystem secure")
    
    def shutdown(self):
        """Simula apagado del sistema"""
        if messagebox.askyesno("Shutdown", "Are you sure you want to shutdown HACKER OS?"):
            self.root.quit()
    
    def run(self):
        """Ejecuta el sistema operativo"""
        # Pantalla de carga inicial
        self.show_loading_screen()
        
        # Iniciar el sistema después de 3 segundos
        self.root.after(3000, self.hide_loading_screen)
        
        self.root.mainloop()
    
    def show_loading_screen(self):
        """Muestra la pantalla de carga"""
        self.loading_frame = tk.Frame(self.root, bg=self.colors['bg'])
        self.loading_frame.pack(fill=tk.BOTH, expand=True)
        
        # Logo de carga
        logo_label = tk.Label(self.loading_frame, text="HACKER OS", 
                            font=("Courier", 48, "bold"), 
                            fg=self.colors['terminal_green'], 
                            bg=self.colors['bg'])
        logo_label.pack(expand=True)
        
        # Barra de progreso
        self.progress_frame = tk.Frame(self.loading_frame, bg=self.colors['bg'])
        self.progress_frame.pack(pady=20)
        
        self.progress_label = tk.Label(self.progress_frame, text="INITIALIZING SYSTEM...", 
                                     font=("Courier", 12), 
                                     fg=self.colors['yellow'], 
                                     bg=self.colors['bg'])
        self.progress_label.pack()
        
        # Barra de progreso visual
        self.progress_bar = tk.Canvas(self.loading_frame, width=400, height=20, 
                                    bg=self.colors['dark_green'], highlightthickness=0)
        self.progress_bar.pack(pady=10)
        
        self.animate_progress()
    
    def animate_progress(self):
        """Anima la barra de progreso"""
        self.progress_bar.delete("progress")
        
        # Simular progreso
        progress = min(100, getattr(self, 'current_progress', 0) + 2)
        self.current_progress = progress
        
        # Dibujar barra
        width = int(400 * progress / 100)
        self.progress_bar.create_rectangle(0, 0, width, 20, 
                                         fill=self.colors['terminal_green'], 
                                         outline="", tags="progress")
        
        # Actualizar texto
        if hasattr(self, 'progress_label'):
            self.progress_label.config(text=f"LOADING... {progress}%")
        
        if progress < 100:
            self.root.after(50, self.animate_progress)
    
    def hide_loading_screen(self):
        """Oculta la pantalla de carga"""
        if hasattr(self, 'loading_frame'):
            self.loading_frame.destroy()

if __name__ == "__main__":
    # Crear y ejecutar el sistema operativo
    os_system = HackerOS()
    os_system.run()