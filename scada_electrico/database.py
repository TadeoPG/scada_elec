import json
import os

class UserDatabase:
    def __init__(self):
        self.users_file = "users.json"
        
        # Usuarios por defecto para compatibilidad - ACTUALIZADO
        self.default_users = {
            'admin': {
                'password': 'admin123',
                'role': 'administrador',
                'nombre': 'Administrador Principal'
            },
            'operador': {
                'password': 'operador123', 
                'role': 'operador',
                'nombre': 'Operador de Turno'
            },
            'supervisor': {
                'password': 'supervisor123',
                'role': 'supervisor', 
                'nombre': 'Supervisor de Planta'
            }
        }
    
    def verify_user(self, username, password):
        """Verificar usuario desde el archivo JSON de UserManager - MEJORADO"""
        try:
            print(f"🔍 Verificando usuario: {username}")
            
            # PRIMERO: Verificar si existe el archivo users.json
            if os.path.exists(self.users_file):
                print("📁 Archivo users.json encontrado, verificando...")
                
                # Cargar usuarios desde el archivo JSON
                with open(self.users_file, 'r', encoding='utf-8') as f:
                    users_data = json.load(f)
                
                print(f"📊 Usuarios en JSON: {list(users_data.keys())}")
                
                # Verificar si el usuario existe en el JSON
                if username in users_data:
                    user_data = users_data[username]
                    print(f"✅ Usuario {username} encontrado en JSON")
                    print(f"📝 Datos del usuario: {user_data}")
                    
                    # Verificar contraseña y si está activo
                    stored_password = user_data.get('password')
                    is_active = user_data.get('activo', True)
                    
                    print(f"🔑 Contraseña almacenada: {stored_password}")
                    print(f"🔑 Contraseña ingresada: {password}")
                    print(f"📊 Usuario activo: {is_active}")
                    
                    if stored_password == password and is_active:
                        print(f"🎯 Login exitoso para {username}")
                        
                        # Formatear datos para compatibilidad con el sistema existente
                        user_info = {
                            'nombre': user_data.get('nombre_completo', username),
                            'role': user_data.get('role', 'operador'),
                            'username': username
                        }
                        print(f"📦 Datos devueltos: {user_info}")
                        return user_info
                    else:
                        print(f"❌ Contraseña incorrecta o usuario inactivo")
                        if stored_password != password:
                            print("❌ Las contraseñas no coinciden")
                        if not is_active:
                            print("❌ Usuario inactivo")
                else:
                    print(f"❌ Usuario {username} no encontrado en JSON")
            
            # SEGUNDO: Si no existe en JSON, verificar usuarios por defecto
            print("🔍 Buscando en usuarios por defecto...")
            return self._check_default_user(username, password)
            
        except Exception as e:
            print(f"❌ Error verificando usuario: {e}")
            # Fallback a usuarios por defecto si hay error
            return self._check_default_user(username, password)
    
    def _check_default_user(self, username, password):
        """Verificar usuarios por defecto (para compatibilidad)"""
        print(f"🔍 Verificando usuario por defecto: {username}")
        
        if username in self.default_users:
            user_data = self.default_users[username]
            if user_data['password'] == password:
                print(f"✅ Usuario por defecto {username} verificado")
                user_info = {
                    'nombre': user_data['nombre'],
                    'role': user_data['role'],
                    'username': username
                }
                print(f"📦 Datos devueltos: {user_info}")
                return user_info
        
        print(f"❌ Usuario {username} no encontrado en ningún lugar")
        return None

class ScadaData:
    def __init__(self):
        self.potencia_total = 45
        self.subestaciones = {
            'Subestación 1': {'potencia': 10, 'max': 15},
            'Subestación 2': {'potencia': 12, 'max': 20},
            'Subestación 3': {'potencia': 23, 'max': 25}
        }
        self.frecuencia = 60
        self.voltaje = 220