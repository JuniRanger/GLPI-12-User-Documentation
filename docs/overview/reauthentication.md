> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/overview/reauthentication.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Reautenticación

Algunas áreas de GLPI son más sensibles que otras: cuentas de usuario, Perfiles y derechos, grupos, configuraciones de autenticación, complementos, registros del sistema, configuración general.

Estar conectado ya no es suficiente para acceder a ellas. Cuando abre una de estas páginas —o activa una de estas acciones—, GLPI le pide que demuestre, una vez más, que realmente es usted. Este breve paso adicional se denomina **reautenticación** (informalmente "modo sudo", por analogía con el comando `sudo` en Linux).

Una vez que la haya superado, mantendrá una ventana de **15 minutos** durante la cual las áreas sensibles se abrirán sin volver a preguntar.

***

## ¿Para qué sirve?

Su sesión de GLPI es una llave. Mientras esté abierta, cualquiera que la obtenga puede actuar en su lugar. La reautenticación limita lo que esa llave por sí sola puede hacer:

* **Estación de trabajo desatendida.** Una sesión dejada abierta en una computadora desbloqueada se puede usar para explorar tickets, pero no para otorgar un Perfil, crear una cuenta de administrador o instalar un complemento.
* **Sesión robada o reutilizada.** Si una cookie de sesión se filtra, el atacante tiene la sesión pero no su contraseña ni su aplicación de autenticación. La escalación de privilegios se bloquea.
* **Enlace o URL trampa.** Un enlace recibido por correo, un mensaje de chat, una imagen en otro sitio pueden hacer que su navegador envíe una solicitud a GLPI en su nombre, por ejemplo, "crear esta cuenta de administrador" o "asignar este Perfil". Dicha solicitud viaja con su sesión y, por lo tanto, solía parecer legítima. Ahora se encuentra con el aviso, y quien haya creado el enlace no puede escribir su contraseña ni su código 2FA por usted.
* **Script inyectado (XSS).** Si un script malicioso logra ejecutarse dentro de una página de GLPI —desde un campo completado por otra persona, un plugin comprometido, una extensión del navegador— hereda su sesión y puede enviar solicitudes sin que usted lo note. Las acciones sensibles ya no continúan. Mejor: una solicitud enviada en segundo plano (AJAX) *no puede* mostrar la solicitud de confirmación, por lo que GLPI la rechaza de inmediato en lugar de ejecutarla. Para realizar una acción sensible, el script tendría que apoderarse de toda la página y producir una prueba genuina de identidad.
* **Un desliz.** La solicitud de confirmación es también una pausa deliberada antes de una acción que cambia quién puede hacer qué en su GLPI.

El principio: **las acciones más dañinas requieren una prueba de identidad reciente**, no solo un inicio de sesión antiguo.

***

## Lo que ve

Cuando un área sensible lo requiere, GLPI abandona la página en la que se encontraba y muestra una pantalla dedicada:

<div align="left"><figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FlckcABVkm9X5IyuzIIYh%2Freauthentication.png?alt=media&amp;token=dcb8a1fc-18bd-4645-9e7b-1291cf632d40" alt="" width="430"><figcaption></figcaption></figure></div>

* **Verify** → si la prueba es correcta, GLPI vuelve a ejecutar automáticamente la acción que habías solicitado: llegas a la página que estabas abriendo o tu formulario se envía, sin tener que repetir nada. Si la prueba es incorrecta, se muestra un mensaje de *Fallo de autenticación* y puedes volver a intentarlo.
* **Cancelar** → regresas a la página de donde viniste y no pasa nada. Cancelar siempre es seguro.

Todo lo que hayas escrito en el formulario se conserva durante el desvío, por lo que una solicitud inesperada nunca te hace perder lo que ingresaste.

***

## Cómo se verifica tu identidad

La solicitud no ofrece opciones: GLPI selecciona el método más seguro disponible en tu cuenta.

| Qué se solicita                                    | Cuándo se aplica                                                         |
| ------------------------------------------------- | ------------------------------------------------------------------------ |
| **Un código de tu aplicación autenticadora** (2FA) | Tienes habilitada la autenticación de dos factores. Siempre se prefiere. |
| **Tu contraseña de GLPI**                            | Tu cuenta es una cuenta local de GLPI con contraseña.                    |
| **Tu contraseña de directorio**                       | Tu cuenta proviene de un servidor LDAP / Active Directory.               |
| **Tu contraseña de CAS**                             | Utilizas un servidor CAS para iniciar sesión en GLPI (método no recomendado)          |
| **Tu contraseña de cuenta de correo**                   | Inicias sesión usando un servidor de correo IMAP                                     |
| **Una confirmación simple** ("confirme esta acción") | No hay un método más seguro disponible en su cuenta (consulte la advertencia a continuación). |

Los complementos pueden agregar su propio método, por ejemplo, una confirmación a través del proveedor de identidad con el que inicia sesión (SSO). Cuando se instala un método de este tipo y se aplica a su cuenta, el mensaje lo muestra en su lugar.

{% hint style="danger" icon="shield-exclamation" %}
**Importante: cuentas que solo obtienen una confirmación.**

Una cuenta que no tiene contraseña local, ni contraseña de directorio, ni 2FA (típicamente una cuenta de SSO puro) no se puede verificar realmente: el mensaje entonces solo solicita un clic de confirmación. Mantiene la pausa deliberada, pero **no** es una comprobación de identidad.

Habilitar la autenticación de dos factores en dichas cuentas —especialmente en las cuentas de administrador— restaura la protección.
{% endhint %}

***

## Cuánto dura

* La ventana se abre **cuando una verificación es exitosa** y dura **15 minutos**.
* Iniciar sesión **no** la abre: la primera acción confidencial de una sesión siempre solicita la verificación.
* No se **extiende** por la actividad. 15 minutos después de la verificación exitosa, la siguiente acción sensible vuelve a solicitar la autenticación, incluso si nunca dejó de trabajar.
* La ventana está vinculada a su sesión: cerrar sesión la cierra.
* La duración es fija en esta versión y no se puede configurar. *(para confirmar: si está previsto que se convierta en una opción de configuración)*

***

## Dónde se aplica

Se requiere la reautenticación en las siguientes áreas. Leerlas es suficiente para activar la solicitud en la mayoría de los casos, no solo escribir.

### Usuarios, permisos, organización

* Usuarios (incluyendo la creación, importación desde una fuente externa, cambio de datos de autenticación)
* Suplantar a otro usuario
* Perfiles y la asignación de Perfiles a los usuarios (autorizaciones)
* Grupos y membresías de grupos

### Autenticación y seguridad

* Directorios LDAP
* Servidores de correo (autenticación IMAP)
* Clientes OAuth
* Cambiar su propia contraseña
* Cambiar su propia configuración de autenticación de dos factores

### Configuración y sistema

* Configuración general
* Configuración de inventario
* Plugins: la lista de plugins y el marketplace, además de las acciones de instalar / desinstalar / habilitar / deshabilitar* Entradas históricas (el registro de quién hizo qué) y los archivos de registro del sistema (visualización, descarga, vaciado, eliminación)

### Acciones masivas

* Una acción masiva dirigida a uno de los tipos de elementos anteriores solicita confirmación una vez y luego se aplica a toda la selección.

!!! info
    *Tu página personal de **Configuración** > **Preferencias** está marcada como sensible en el código, pero la página en sí no activa la solicitud. Sin embargo, cambiar la contraseña requerirá volver a autenticarse.*

Todo lo demás —tickets, activos, base de conocimiento, reportes, tableros…— no se ve afectado. Un usuario que nunca se acerca a la administración jamás ve la solicitud.

***

## Administradores

!!! info
    **No se puede configurar desde la interfaz.** No hay ninguna opción, ninguna excepción por perfil ni ningún retraso ajustable.

!!! warning
    **Se puede deshabilitar globalmente, y no debería hacerse.** Configurar la constante `GLPI_DISABLE_REAUTH` en el archivo de configuración local desactiva todas las solicitudes. Hacerlo disminuye el nivel de seguridad de toda la instancia: una sesión robada otorga entonces poder administrativo total. Mientras esté configurada, se muestra una **advertencia en el tablero** de los administradores. La constante es una vía de escape temporal, planeada para su eliminación en una futura versión 12.x; no base ningún flujo de trabajo en ella.

### Recomendaciones

* Habilite la autenticación de dos factores en las cuentas de administrador. Es tanto la prueba más sólida en la solicitud como la única real para las cuentas sin contraseña en GLPI o en un directorio.
* Revise las cuentas que solo obtendrían la solicitud de confirmación (cuentas de SSO sin 2FA), especialmente aquellas que poseen derechos de configuración o de administración de usuarios.
* No confunda la reautenticación con los derechos. Nunca otorga nada: una acción ya prohibida por un perfil sigue estando prohibida. Solo añade una condición por encima de los derechos existentes.

### Notas de soporte

* La verificación LDAP falla de manera restrictiva: una interrupción del directorio bloquea las acciones sensibles en lugar de permitirlas.
* Los plugins pueden proporcionar su propio método de verificación; consulte en la documentación del plugin qué solicita su aviso.

***

## No cubierto por este mecanismo

* No protege contra una contraseña comprometida o un autenticador comprometido: solo hace que una *sesión* desatendida o robada sea mucho menos útil.
* Contra un script inyectado, eleva la valla sin cerrar la puerta por completo: dicho script no puede pasar la solicitud por sí mismo, pero puede actuar durante una ventana que usted ya ha abierto, y podría intentar imitar la solicitud para capturar lo que escribe. La reautenticación es una segunda línea de defensa, no un sustituto para corregir la inyección.
* No registra un rastro de auditoría específico de las solicitudes en sí. *(por confirmar)*
* Se aplica a la interfaz web, no a la API, la CLI o los agentes de inventario.


---