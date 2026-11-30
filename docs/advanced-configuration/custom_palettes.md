> Para ver el índice completo de la documentación, consulte [llms.txt](https://help.glpi-project.org/llms.txt). Las versiones en Markdown de las páginas de documentación están disponibles agregando `.md` a las URL de las páginas; esta página está disponible como [Markdown](https://help.glpi-project.org/glpi-12/advanced-configuration/custom_palettes.md). Los agentes también pueden buscar y leer esta documentación a través de su [servidor MCP](https://help.glpi-project.org/~gitbook/mcp).

# Crear paletas personalizadas

Las paletas personalizadas (o temas) son compatibles a partir de GLPI 11.0. Son archivos SCSS que contienen reglas CSS y se pueden utilizar de la misma manera que las paletas integradas.

Las paletas personalizadas deben colocarse en la carpeta `files/_themes` dentro de su instalación de GLPI o en la ubicación determinada por las opciones de configuración `GLPI_VAR_DIR` o `GLPI_THEMES_DIR` si las ha modificado.

Todos los archivos de paleta se cargan en todo momento. Esto permite una vista previa instantánea al cambiar la selección de paleta en las preferencias del usuario y también facilita la depuración. Debido a esto, las reglas CSS dentro de las paletas deben restringirse utilizando el selector `:root[data-glpi-theme='mycustompalette']` (donde *mycustompalette* es el nombre del archivo y, por lo tanto, de la paleta).

Las paletas personalizadas también deben intentar restringirse a cambiar únicamente las variables CSS que tienen el prefijo `--tblr` o `--glpi`. Esto ayuda a mantener uniformes los estilos de GLPI. Sin embargo, también es libre de realizar ajustes precisos cambiando las propiedades CSS en elementos específicos.

Las paletas personalizadas pueden definir una vista previa de "muestra" (swatch), que normalmente consta de cuatro colores que representan la paleta y se muestran en la lista desplegable junto al nombre de la paleta. Esto se puede lograr de dos maneras:

1. La opción recomendada es agregar variables CSS `--glpi-palette-color-n` a la raíz del CSS de la paleta para los cuatro colores. Estas variables deben configurarse estáticamente con colores y no se pueden calcular ni basarse en otras propiedades CSS.
2. La otra opción es crear una imagen "mycustompalette.png" dentro de una carpeta "previews" en la ubicación donde colocó el CSS de su paleta personalizada. Estas imágenes de vista previa deben tener 60 por 20 píxeles para garantizar que se muestren correctamente.

Ejemplo:

```scss
:root[data-glpi-theme="mycustompalette"] {
    --tblr-primary-rgb: 142, 197, 71;
    --tblr-secondary: #768363;
    --tblr-secondary-fg: #fcfcfc;
    --tblr-link-color-rgb: 69, 148, 54;
    --glpi-mainmenu-bg: #459436;
    --glpi-mainmenu-fg: #f4f6fa;
    --glpi-palette-color-1: #768363;
    --glpi-palette-color-2: #459436;
    --glpi-palette-color-3: #fcfcfc;
    --glpi-palette-color-4: #f4f6fa;
}
```

Todas las paletas se consideran una extensión de la paleta base, que es `Auror`.

Si desea que su paleta personalizada sea considerada una paleta oscura, también necesitará incluir `$is-dark: true;` en alguna parte dentro del archivo de la paleta. A diferencia de las reglas CSS, esta variable SCSS no necesita establecerse dentro de un selector `:root[data-glpi-theme]`, ya que GLPI solo comprobará si existe en alguna parte del archivo durante la carga y etiquetará la paleta como oscura si se encuentra. Cuando una paleta se considera oscura, se establece un atributo adicional `data-glpi-theme-dark` en el elemento HTML raíz con el valor '1'. Esto incluirá automáticamente algunas reglas CSS para ayudar a que GLPI se vea correctamente.

Ejemplo:

```scss
$is-dark: true;
:root[data-glpi-theme="mydarkpalette"] {
    --tblr-primary-rgb: 142, 197, 71;
    --tblr-secondary: #768363;
    --tblr-secondary-fg: #fcfcfc;
    --tblr-link-color-rgb: 69, 148, 54;
    --glpi-mainmenu-bg: #459436;
    --glpi-mainmenu-fg: #f4f6fa;
    --glpi-palette-color-1: #768363;
    --glpi-palette-color-2: #459436;
    --glpi-palette-color-3: #fcfcfc;
    --glpi-palette-color-4: #f4f6fa;
}
```


## Ejemplo de variables

Estas variables también se pueden usar en **`Administration`** > **`Entities`** > *Mi\_entidad* > **`UI customization`**.

### Colores principales

```css
:root {
  --tblr-primary: #ffffff;
  --tblr-secondary: #ffffff;
  --tblr-success: #ffffff;
  --tblr-info: #ffffff;
  --tblr-body-font-family: sans-serif;
  --tblr-body-color: #ffffff;
  --tblr-body-bg: #ffffff;
}
```

Estas variables CSS globales se utilizan en todas sus hojas de estilo para garantizar la consistencia de los colores y las fuentes.

### Estilos de la barra lateral y el menú de navegación

#### Barras de navegación

**Barra de menú (Vertical u Horizontal)**

```css
.sidebar, .topbar {
	background-color: rgb(0, 0, 0);
}

```

**Barra de navegación (Navbar)**

```css
.navbar-expand-md {
	background-color: #ffffff;
    color: #ffffff;
}
```

**Elementos de la barra de navegación**

```css
.sidebar #navbar-menu .nav-item .nav-link.show, .sidebar #navbar-menu .nav-item .nav-link.active {
  border-left-color: #ffffff;
  color: #ffffff;
}

.sidebar #navbar-menu .nav-item:hover .nav-link {
  border-left-color: #ffffff;
  color: #ffffff;
  background-color: rgba(0, 0, 0, 0.1);
}
```

Estos estilos se aplican a la barra lateral y al menú de navegación en el lado izquierdo de la aplicación. Definen los colores de fondo, los colores de texto y los colores de los bordes de los enlaces.

### Estilos de entrada

```css
.form-check-input:checked {
  background-color: #ffffff;
}

.form-check-input[type="checkbox"]:indeterminate {
  background-color: #ffffff;
  border-color: #ffffff;
}
```

Estos estilos definen el comportamiento visual de los checkboxes cuando están seleccionados o en estado indeterminado.

### Progress bar styles

```css
.progress-bar {
  display: flex;
  flex-direction: column;
  justify-content: center;
  overflow: hidden;
  color: #ffffff;
  text-align: center;
  white-space: nowrap;
  background-color: #ffffff;
  transition: width 0.6s ease;
}
```

La barra de progreso es blanca (#ffffff). La animación está configurada para que el ancho de la barra cambie gradualmente en lugar de saltar a su nuevo valor.

### Estilos de botón

```css
.btn-primary, .btn-outline-primary, .btn-ghost-primary {
  --tblr-btn-color: #ffffff;
  --tblr-btn-color-interactive: #ffffff;
  --tblr-btn-color-text: #ffffff;
}
```


#### Botón principal

```css
.btn-primary {
	background-color: rgb(0, 0, 0);
}
```


#### Botón secundario

```css
.btn-secondary {
	background-color: rgb(0, 0, 0);
}
```


#### Botón secundario de contorno

```css
.btn-outline-secondary {
	border-color: rgb(0, 0, 0); /* Outline color */
	color: rgb(0, 0, 0); /* Content color */
}
```

Los botones de su aplicación tienen un color primario, un color interactivo (es decir, al pasar el cursor o hacer clic), un color de texto y, a veces, un color de contorno.

### Otros estilos

#### Familia de fuentes

```css
body {
 	font-family: sans-serif;
}
```


#### Color de fondo

```css
body {
  	background-color: #ffffff;
}
```


---