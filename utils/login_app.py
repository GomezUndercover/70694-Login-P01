import tkinter as tk
from tkinter import messagebox
from . import password_manager as pm
import os
from PIL import Image, ImageTk

class LoginApp:
    
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Login")
        self.root.configure(bg='#f0f0f0')
        
        self.create_widgets()
    
    def create_widgets(self):
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(expand=True, fill='both')
        
        # Título
        title_label = tk.Label(
            main_frame, 
            text="Inicio de Sesión", 
            font=('Arial', 18, 'bold'),
            bg='#f0f0f0',
            fg='#333333'
        )
        title_label.pack(pady=(0, 30))
        
        # Frame para campos de entrada
        input_frame = tk.Frame(main_frame, bg='#f0f0f0')
        input_frame.pack(pady=10)
        
        # Usuario
        user_label = tk.Label(
            input_frame, 
            text="Usuario:", 
            font=('Arial', 12),
            bg='#f0f0f0',
            anchor='w',
            width=15
        )
        user_label.grid(row=0, column=0, padx=5, pady=10, sticky='w')
        
        self.user_entry = tk.Entry(
            input_frame, 
            font=('Arial', 12),
            width=20
        )
        self.user_entry.grid(row=0, column=1, padx=5, pady=10)
        self.user_entry.focus()  # Focus al iniciar
        
        # Contraseña
        pass_label = tk.Label(
            input_frame, 
            text="Contraseña:", 
            font=('Arial', 12),
            bg='#f0f0f0',
            anchor='w',
            width=15
        )
        pass_label.grid(row=1, column=0, padx=5, pady=10, sticky='w')
        
        self.pass_entry = tk.Entry(
            input_frame, 
            font=('Arial', 12),
            width=20,
            show='*'  # Oculta la contraseña
        )
        self.pass_entry.grid(row=1, column=1, padx=5, pady=10)
        
        # Bind Enter key para login
        self.pass_entry.bind('<Return>', lambda event: self.login())
        
        # Botones
        button_frame = tk.Frame(main_frame, bg='#f0f0f0')
        button_frame.pack(pady=20)
        
        login_btn = tk.Button(
            button_frame,
            text="Iniciar Sesión",
            font=('Arial', 12, 'bold'),
            bg='#4CAF50',
            fg='white',
            width=12,
            command=self.login
        )
        
        sigin_btn = tk.Button(
            button_frame,
            text="Registrarse",
            font=('Arial', 12, 'bold'),
            bg="#4C65AF",
            fg='white',
            width=12,
            command=self.register
        )
        
        login_btn.pack(pady=5)
        sigin_btn.pack(pady=1)
        
        clear_btn = tk.Button(
            button_frame,
            text="Limpiar",
            font=('Arial', 10),
            bg='#f44336',
            fg='white',
            width=10,
            command=self.clear_fields
        )
        clear_btn.pack(pady=5)
        
        # Información de usuarios demo
        info_frame = tk.Frame(main_frame, bg='#f0f0f0')
        info_frame.pack(pady=20)
        

        
    def register(self):
        # ======== NUEVO CODIGO ======== #

        # cargar usuarios existentes
        pm.users = pm.load_users()
        username = self.user_entry.get().strip()

        if username in pm.users:
            return messagebox.showerror("Error", "Usuario ya existe")
        
        # validar contraseña segura y mostrar mensaje de error con razon de no serlo
        while True:
            password = self.pass_entry.get().strip()
            is_strong, msg = pm.is_password_strong(password)
            if is_strong:
                break
            else:
                return messagebox.showerror("Error", msg)
        salt = os.urandom(16)
        hashed_password = pm.hash_password(password, salt)

        pm.users[username] = {
            'password': hashed_password, 
            'salt': salt.hex()
        }

        pm.save_users(pm.users)
        self.clear_fields()
        return messagebox.showinfo("Éxito", "Usuario registrado exitosamente!")
    
    def login(self):
        """Verifica las credenciales del usuario"""

        # +++++++ NUEVO CODIGO +++++++ #

        # cargar usuarios existentes
        pm.users = pm.load_users()
        
        username = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()
        
        if username not in pm.users:
            messagebox.showerror("Error", "Credenciales inválidas")
            return
        
        # recuperar datos de usuarios, obtener salt y hashed_password
        user_data = pm.users[username]
        stored_salt = bytes.fromhex(user_data['salt'])
        stored_hashed_password = user_data['password']

        # hashear la contraseña ingresada con el salt almacenado
        entered_hashed_password = pm.hash_password(password, stored_salt)

        # comparar hashed_password ingresada con la almacenada
        if entered_hashed_password == stored_hashed_password:
            messagebox.showinfo("Éxito", f"¡Bienvenido, {username}!")
            self.open_dashboard(username)
        else:
            messagebox.showerror("Error", "Contraseña o usuario inválidos")

    def clear_fields(self):
        """Limpia los campos de entrada"""
        self.user_entry.delete(0, tk.END)
        self.pass_entry.delete(0, tk.END)
        self.user_entry.focus()
    
    def open_dashboard(self, username):
        """Abre la ventana principal después del login exitoso"""
        # Cerrar ventana de login
        self.root.destroy()
        

        # Crear nueva ventana
        dashboard = tk.Tk()
        dashboard.title("Dashboard Principal")

        canvas1 = tk.Canvas(dashboard, width = 600, height = 400)
        canvas1.pack(fill = "both", expand = True)
   
        try:
            image = Image.open("bob.jpg")
            image = image.resize((600, 500))
            tk_image = ImageTk.PhotoImage(image)
            canvas1.create_image(0, 0, image=tk_image, anchor="nw")
        except tk.TclError:
            print("Error: The image file 'bob.jpg' was not found.")

        # Bienvenida
        welcome_label = tk.Label(
            dashboard,
            text=f"Bienvenido al Sistema, {username}!",
            font=('Arial', 16, 'bold'),
            fg='#333333'
        )
        
        # Botón de salir
        logout_btn = tk.Button(
            dashboard,
            text="Cerrar Sesión",
            font=('Arial', 12),
            bg='#ff9800',
            fg='white',
            command=dashboard.quit
        )

        canvas1.create_window(300, 150, window=welcome_label)
        canvas1.create_window(300, 220, window=logout_btn)

        dashboard.mainloop()

def main():
    # Crear ventana principal
    root = tk.Tk()
    
    # Centrar ventana en la pantalla
    window_width = 400
    window_height = 400
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2
    root.geometry(f'{window_width}x{window_height}+{x}+{y}')
    
    # Iniciar aplicación
    app = LoginApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()