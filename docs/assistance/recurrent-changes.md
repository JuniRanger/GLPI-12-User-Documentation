> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/assistance/recurrent-changes.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Cambios recurrentes

## Descripción general

**Cambios recurrentes** es una nueva característica principal en GLPI 11 que automatiza la creación de solicitudes de cambio de forma periódica.

## ¿Por qué usarlo?

* Creación automática de cambios según una frecuencia definida
* Uso de plantillas de cambio predefinidas
* Gestión de calendarios para cumplir con las horas de trabajo
* Creación anticipada para permitir la planificación
* Soporte para Entidades y recursividad
* Activación/desactivación simple

## Prerrequisitos

**Perfil** requerido: Permiso de "Cambios recurrentes" (lectura/escritura según sea necesario)

**Acceso a plantillas**: Permiso de "ITILTemplate" para configurar plantillas

## Configuración de **cambios recurrentes**

### **Navegando por la interfaz**

* En el menú principal, haga clic en **Soporte**
* Seleccione **Cambios recurrentes** en el submenú
* En la página de Cambios recurrentes, haga clic en **Agregar**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/WpGSZKSDMIBxMVRC8uYS/add_recurrent_change.png" alt=""><figcaption></figcaption></figure>

### **Configuración básica**

<figure><img src="https://content.gitbook.com/content/uys4bnfAs7Oe2yWUUh3p/blobs/OhmiUSfTT1BE0IvZQ9LC/basic_info_recurrent_change.png" alt=""><figcaption></figcaption></figure>

* **Nombre**: Nombre descriptivo del cambio recurrente
* **Comentario**: Descripción del cambio recurrente *(opcional)*
* **Activo**: Habilitar/Deshabilitar la creación de cambios recurrentes

### **Adición de la plantilla de cambio**

Al crear el cambio, GLPI utilizará la configuración de la plantilla asociada. Esto es útil para configurar campos predefinidos, obligatorios y ocultos.

### **Configuración de tiempo**

**Fecha de inicio**: Fecha a partir de la cual se inicia la recurrencia

**Fecha de finalización**: Fecha de parada automática *(opcional)*

**Periodicidad**: Tiempo de espera entre la creación de dos cambios recurrentes

**Creación preliminar**: Límite de tiempo para crear el cambio antes de la fecha de inicio (hasta 2 semanas) *(opcional)*

**Calendario**: Restricción a las horas laborables (opcional)


---