# Maqueta Sans

[English](README.md) · **Español**

Tres fuentes que dibujan pantallas de Salesforce, mensajes de chat y flows a partir de texto. No hay JavaScript ni
imágenes: el dibujo lo hace el archivo de la fuente, y si lo copiás sale el texto.

![Renglones de texto que se vuelven una pantalla de Salesforce, un mensaje de chat y un flow](docs/demo-es.gif)

## Para usarla

Bajá un archivo de [`fuentes/es`](fuentes/es) (entiende palabras en español) o de [`fuentes/en`](fuentes/en) (en inglés),
ponelo al lado de tu página y escribí adentro de un `<pre>`:

```html
<meta charset="utf-8">
<style>
@font-face {
  font-family: "Maqueta Pantalla";
  src: url(MaquetaPantalla.woff2) format("woff2");
}
.pantalla {
  font: 16px "Maqueta Pantalla";
  white-space: pre;
  color: #0176d3;
}
</style>

<pre class="pantalla">
# Cuenta: Panadería Sol [Editar] [Borrar]
> Prospecto > Calificado > *Propuesta > Ganada
~ *Detalles ~ Relacionado ~ Actividad
## Datos de la cuenta
Nombre*: Panadería Sol | Teléfono: 11 5555 0101
Rubro: &lt;Gastronomía> | Dueño: @Ana Pérez
</pre>
```

| Fuente | Dibuja | La hoja a 16 px | Archivo |
| --- | --- | --- | --- |
| Maqueta Pantalla | Una pantalla de registro de Salesforce | 720 px de ancho, 48 px por renglón | 64 KB |
| Maqueta Chat | Un mensaje de chat, al estilo de Slack | 600 px de ancho, 26 px por renglón | 95 KB |
| Maqueta Flow | Un flow, al estilo de Flow Builder | 720 px de ancho, 64 px por renglón | 28 KB |

La versión oscura de cada una es otro archivo, `-oscura.woff2`. Para probarlas sin escribir código, bajá
[`index.html`](index.html) y abrilo: es una sola página con todo adentro.

## Qué se escribe

El primer signo dice qué es cada renglón. Cada renglón se dibuja solo.

### Maqueta Pantalla

```text
# Cuenta: Panadería Sol [Editar] [Borrar]
> Prospecto > Calificado > *Propuesta > Ganada
~ *Detalles ~ Relacionado ~ Actividad
## Datos de la cuenta
Nombre*: Panadería Sol | Teléfono: 11 5555 0101
Rubro: <Gastronomía> | Dueño: @Ana Pérez
Activa: [x] | Acepta mails: [ ]
|| Producto | Cantidad | Precio
| Horno a gas | 2 | $ 450.000
[Guardar] [Cancelar]
```

- El ícono sale de la primera palabra: `Cuenta`, `Oportunidad`, `Contacto` o `Caso`. Con otra palabra, sale uno genérico.
- Los campos son `Nombre: valor`, separados por `|`. `Nombre*` es obligatorio, `<valor>` una lista, `@valor` una búsqueda y
  `[x]` una casilla. En las etapas y las pestañas, `*` marca la actual.
- Los botones, los vínculos y la etapa actual toman el `color` del texto, así podés usar el de tu cliente.
- Con `font-feature-settings: "ss01"` pasa a modo edición y marca en rojo los obligatorios vacíos.

### Maqueta Chat

```text
@Avisos de soporte | 10:42
# :alerta: Pedido demorado
El pedido de *Panadería Sol* sale _mañana a la tarde_.
Lo sigue @Ana en #entregas, caso `00001234`.
| Cliente: Panadería Sol | Prioridad: Alta
- Avisar al cliente
> No puedo abrir sin el horno.
---
[*Tomar el caso] [Ver en Salesforce] [!Cancelar]
~ :reloj: Enviado por el flow Avisos de entrega
+ :ojos: 3 :check: 1 :corazon: 12
```

Emojis que dibuja: `:check:` `:alerta:` `:fuego:` `:ojos:` `:reloj:` `:corazon:` `:fiesta:`.

### Maqueta Flow

```text
inicio: Se crea un caso
buscar: La cuenta del cliente
decisión: ¿Es urgente?
- Sí | No
correo: Avisar al gerente | asignar: Prioridad normal
crear: Tarea para hoy |
+ | +
actualizar: El caso
fin
```

- Pasos: `inicio`, `pantalla`, `buscar` (o `traer`), `crear`, `actualizar`, `borrar`, `decisión`, `asignar`, `bucle`, `acción`, `correo`,
  `esperar`, `subflow` y `fin`. Cualquier otra palabra sale como paso gris.
- `-` nombra los caminos, `+` los vuelve a juntar y `.` marca el que ya terminó.

## Hasta dónde llega

- Pantalla: hasta 4 campos por renglón, 8 etapas, 6 columnas de tabla y 3 botones arriba. Chat: 3 campos por renglón. Flow:
  4 caminos por decisión, sin una decisión adentro de otra.
- Un texto largo no baja al renglón siguiente: se corta o se pasa de su lugar.
- Las filas de una tabla y los caminos de un flow llevan todas las `|`, aunque una celda quede vacía.
- Un emoji común o una letra de otro alfabeto corta el renglón.
- Es un dibujo: los campos y los botones no se pueden tocar.
- Probada en Chrome, Edge, Firefox y el WebKit de Playwright. Falta probarla en Safari en una Mac o un iPhone de verdad.

## Para armarla

Necesitás Python 3.

```bash
git clone https://github.com/jonathanleiva15/maqueta-sans.git
cd maqueta-sans
pip install fonttools brotli
python src/armar.py
```

`src/motor.py` tiene lo común y explica cómo funciona; `pantalla.py`, `chat.py` y `flow.py` hacen cada fuente. Las palabras de
cada idioma están juntas, como `di('Cuenta', 'Account')`. También arma los `.ttf`, por si querés instalarlas.

## Créditos y licencias

- La idea sale de [Mermaid Sans](https://github.com/ericclemmons/mermaid-sans), de Eric Clemmons, una fuente que dibuja
  diagramas a partir de texto.
- Las letras son de [Inter](https://github.com/rsms/inter), [Lato](https://www.latofonts.com/) e
  [IBM Plex Mono](https://github.com/IBM/plex). La página de prueba usa [Chivo](https://github.com/Omnibus-Type/Chivo).
- Fuentes: [SIL Open Font License 1.1](OFL.txt). Código: [MIT](LICENSE).

Es una prueba personal, sin relación con Salesforce ni con Slack. Los datos de los ejemplos son inventados.
