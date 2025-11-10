import tkinter as tk
from tkinter import messagebox
from login_window import LoginWindow
from admin_dashboard import AdminDashboard
from operador_dashboard import OperadorDashboard
from supervisor_dashboard import SupervisorDashboard

class SCADAApp:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_main_window()
        
    def setup_main_window(self):
        """Configurar ventana principal temporal"""
        self.root.withdraw()  # Ocultar ventana principal inicialmente
        
    def start_login(self):
        """Iniciar ventana de login"""
        login_root = tk.Toplevel(self.root)
        login_window = LoginWindow(login_root, self.on_login_success)
        
    def on_login_success(self, user_data):
        """Callback cuando el login es exitoso"""
        print(f"✅ Login exitoso para: {user_data['nombre']}")
        
        # Cerrar todas las ventanas de login
        for window in self.root.winfo_children():
            if isinstance(window, tk.Toplevel):
                window.destroy()
        
        # Mostrar ventana principal
        self.show_main_application(user_data)
        
    def show_main_application(self, user_data):
        """Mostrar la aplicación principal según el rol"""
        print(f"🎯 Iniciando aplicación principal para: {user_data['nombre']}")
        print(f"👤 Rol detectado: {user_data['role']}")
        
        # Crear nueva ventana para la aplicación principal
        app_root = tk.Toplevel(self.root)
        app_root.title(f"SCADA ELÉCTRICO - {user_data['nombre']} ({user_data['role']})")
        app_root.geometry("1400x800")
        app_root.configure(bg='#0f172a')
        
        # Configurar para que sea la ventana principal
        app_root.protocol("WM_DELETE_WINDOW", self.on_app_close)
        
        # Crear la aplicación principal según el rol - CORREGIDO
        try:
            role = user_data['role'].lower()
            print(f"🔧 Creando dashboard para rol: {role}")
            
            if role in ['administrador', 'admin']:
                from admin_dashboard import AdminDashboard
                app = AdminDashboard(app_root, user_data, self.on_logout)
                print("✅ Dashboard de ADMINISTRADOR creado")
                
            elif role == 'supervisor':
                from admin_dashboard import AdminDashboard  # O crear SupervisorDashboard
                app = AdminDashboard(app_root, user_data, self.on_logout)
                print("✅ Dashboard de SUPERVISOR creado")
                # Nota: Aquí deberías crear un SupervisorDashboard si lo tienes
                
            elif role == 'operador':
                from admin_dashboard import AdminDashboard  # O crear OperadorDashboard  
                app = AdminDashboard(app_root, user_data, self.on_logout)
                print("✅ Dashboard de OPERADOR creado")
                # Nota: Aquí deberías crear un OperadorDashboard si lo tienes
                
            else:
                # Rol desconocido, usar admin por defecto
                from admin_dashboard import AdminDashboard
                app = AdminDashboard(app_root, user_data, self.on_logout)
                print("⚠️  Rol desconocido, usando dashboard de ADMIN por defecto")
                
        except Exception as e:
            print(f"❌ Error creando dashboard: {e}")
            import traceback
            traceback.print_exc()
            messagebox.showerror("Error", f"No se pudo crear la interfaz: {e}")
            return
        
        # Centrar ventana
        self.center_window(app_root)
        
        print("✅ Aplicación principal iniciada correctamente")
        
    def on_logout(self):
        """Callback para logout"""
        print("🔒 Cerrando sesión...")
        
        # Cerrar ventana de aplicación
        for window in self.root.winfo_children():
            if isinstance(window, tk.Toplevel):
                window.destroy()
        
        # Volver a mostrar login
        self.start_login()
        
    def on_app_close(self):
        """Cuando se cierra la aplicación"""
        print("👋 Cerrando aplicación SCADA")
        self.root.quit()
        
    def center_window(self, window):
        """Centrar ventana en la pantalla"""
        window.update_idletasks()
        width = window.winfo_width()
        height = window.winfo_height()
        x = (window.winfo_screenwidth() // 2) - (width // 2)
        y = (window.winfo_screenheight() // 2) - (height // 2)
        window.geometry(f'{width}x{height}+{x}+{y}')
        
    def run(self):
        """Ejecutar la aplicación"""
        print("🚀 Iniciando Sistema SCADA Eléctrico")
        self.start_login()
        self.root.mainloop()

if __name__ == "__main__":
    app = SCADAApp()
    app.run()