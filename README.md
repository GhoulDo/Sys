# HACKER OS v2.0.1
## Sistema Operativo Simulado con Temática Hacker/OSINT

### 🚀 Descripción
HACKER OS es una interfaz gráfica simulada de sistema operativo diseñada específicamente para la clase de Diseño Gráfico de Interfaces. La temática se centra en herramientas de OSINT (Open Source Intelligence) y hacking, con una estética visual impresionante que simula un entorno de trabajo de un investigador digital.

### ✨ Características Principales

#### 🎨 Diseño Visual
- **Interfaz de pantalla completa** con temática hacker
- **Colores característicos**: Verde terminal, rojo, azul, púrpura sobre fondo negro
- **Efectos visuales**: Líneas de terminal animadas, barras de progreso, efectos de carga
- **Tipografía**: Fuente Courier para simular terminales de comandos
- **Animaciones**: Efectos de carga, actualización en tiempo real

#### 🖥️ Componentes del Sistema
- **Pantalla de carga inicial** con barra de progreso
- **Escritorio principal** con iconos de aplicaciones
- **Barra de tareas** con información del sistema
- **Menú de inicio** con opciones del sistema
- **Ventanas de aplicaciones** con decoraciones personalizadas

#### 🔧 Aplicaciones Incluidas

1. **OSINT Investigation Suite**
   - Herramientas de investigación de código abierto
   - Simulación de búsquedas en bases de datos
   - Terminal de salida con resultados

2. **Network Penetration Scanner**
   - Escáner de red simulado
   - Configuración de rangos IP
   - Resultados de escaneo en tiempo real

3. **Social Media Intelligence**
   - Rastreador de redes sociales
   - Búsqueda por nombre de usuario
   - Análisis de múltiples plataformas

4. **Data Mining & Analysis**
   - Módulos de análisis de datos
   - Reconocimiento de patrones
   - Análisis de comportamiento

5. **Encryption & Security Suite**
   - Herramientas de encriptación
   - Generador de claves RSA
   - Suite de seguridad

6. **Terminal**
   - Terminal de comandos simulada
   - Interfaz de línea de comandos

7. **File Manager**
   - Administrador de archivos
   - Lista de archivos del sistema

8. **System Administration**
   - Configuración del sistema
   - Panel de administración

### 🛠️ Instalación y Uso

#### Requisitos del Sistema
- Python 3.6 o superior
- tkinter (incluido con Python)
- Sistema operativo Linux/Windows/macOS

#### Instalación
1. Clona o descarga el proyecto
2. Navega al directorio del proyecto
3. Ejecuta el sistema:

```bash
python3 hacker_os.py
```

#### Auto-inicio (Opcional)
Para que el sistema se inicie automáticamente al encender la computadora:

1. **Linux**: Agrega la siguiente línea al archivo `~/.bashrc` o `~/.profile`:
```bash
/workspace/startup_hacker_os.sh &
```

2. **Windows**: Crea un acceso directo en la carpeta de inicio
3. **macOS**: Agrega a los elementos de inicio en Preferencias del Sistema

### 🎯 Características de Diseño

#### Paleta de Colores
- **Fondo principal**: Negro (#000000)
- **Verde terminal**: #00ff00
- **Verde matrix**: #00ff41
- **Rojo**: #ff0000
- **Naranja**: #ff6600
- **Azul**: #0099ff
- **Púrpura**: #9900ff
- **Amarillo**: #ffff00
- **Blanco**: #ffffff

#### Elementos Visuales
- **Bordes**: Líneas verdes brillantes
- **Efectos**: Animaciones de carga y progreso
- **Tipografía**: Courier para simular terminales
- **Iconos**: Diseño minimalista con caracteres ASCII

### 🚨 Advertencias Importantes

⚠️ **SOLO PARA FINES EDUCATIVOS**
- Este es un simulador visual únicamente
- No realiza funciones reales de hacking o OSINT
- Diseñado exclusivamente para demostración de interfaz
- No debe usarse para actividades ilegales

### 📚 Uso en Clase

Este proyecto está diseñado para demostrar:
- **Diseño de interfaces gráficas** con temática específica
- **Elementos visuales** y efectos de usuario
- **Organización de componentes** en una interfaz compleja
- **Paleta de colores** y tipografía temática
- **Animaciones** y efectos visuales

### 🔧 Personalización

El código está estructurado para facilitar la personalización:
- **Colores**: Modifica el diccionario `colors` en la clase `HackerOS`
- **Aplicaciones**: Agrega nuevas aplicaciones en los métodos correspondientes
- **Efectos**: Personaliza las animaciones en los métodos de efectos
- **Contenido**: Modifica los textos y mensajes según tus necesidades

### 📝 Notas Técnicas

- **Arquitectura**: Programación orientada a objetos con tkinter
- **Threading**: Efectos visuales ejecutados en hilos separados
- **Responsive**: Interfaz adaptable a diferentes tamaños de pantalla
- **Modular**: Código organizado en métodos específicos para cada componente

### 🎓 Créditos

Desarrollado para la clase de Diseño Gráfico de Interfaces
- **Temática**: Hacker/OSINT
- **Enfoque**: Diseño visual y experiencia de usuario
- **Tecnología**: Python + tkinter

---

**¡Disfruta explorando tu sistema operativo hacker!** 🚀💻