> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/manage-my-preferences/manage-my-password.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Administrar mi contraseña

El formulario de cambio de contraseña se encuentra en las [preferencias de usuario](broken://pages/LOLrF1HdlNWsNH0Z0kPj).

<div align="left"><figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FzzJY9a7rob8K0SC38Ptw%2Fmenu-settings.png?alt=media&amp;token=8577f9a9-1bfb-4d9b-8315-e3632a098eb1" alt=""><figcaption><p>Configuración de usuario</p></figcaption></figure></div>

Debe ingresar y confirmar su contraseña antes de la validación. El administrador puede deshabilitar esta función, en cuyo caso el área de cambio de contraseña no aparecerá.

<div align="left"><figure><img src="https://304570660-files.gitbook.io/~/files/v0/b/gitbook-x-prod.appspot.com/o/spaces%2Fuys4bnfAs7Oe2yWUUh3p%2Fuploads%2FKD4Jb3fAIKmpj0MjEdoj%2Fchange-password.png?alt=media&amp;token=88971b9a-971f-45d4-adc4-fa8fc71355bb" alt=""><figcaption><p>Cambiar contraseña</p></figcaption></figure></div>

Si el usuario ha olvidado su contraseña, se le ofrece la opción de restablecerla desde la página de inicio de sesión. **El enlace solo aparece si las notificaciones están habilitadas**.

Solo los usuarios que tienen una dirección de correo electrónico definida en GLPI y que no se autentican mediante una fuente externa (LDAP, servidor de correo, etc.) pueden usar esta función. Una vez que se realiza la solicitud de renovación ingresando su dirección de correo electrónico, el usuario recibe un correo electrónico que proporciona un enlace para restablecer su contraseña.

!!! info
    Si está utilizando una fuente de autenticación externa (como LDAP, SSO, etc.), restablezca su contraseña desde su proveedor de identidad.

Las contraseñas deben cumplir con la política de seguridad definida. Luego se realiza una verificación en tiempo real de la contraseña ingresada.

Consulte la pestaña [configuración de seguridad](https://help.glpi-project.org/glpi-12/setup/security.md).


---