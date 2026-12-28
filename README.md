# Maqueta Sans

**English** · [Español](README.es.md)

Three fonts that draw Salesforce record pages, chat messages and flows from plain text. No JavaScript and no images: the
font file does the drawing, and if you copy it you get the text back.

![Lines of text turning into a Salesforce record page, a chat message and a flow](docs/demo-en.gif)

## Use it

Take a file from [`fuentes/en`](fuentes/en) (understands English words) or [`fuentes/es`](fuentes/es) (Spanish words), put
it next to your page and write inside a `<pre>`:

```html
<meta charset="utf-8">
<style>
@font-face {
  font-family: "Maqueta Pantalla";
  src: url(MaquetaPantalla.woff2) format("woff2");
}
.screen {
  font: 16px "Maqueta Pantalla";
  white-space: pre;
  color: #0176d3;
}
</style>

<pre class="screen">
# Account: Sunny Bakery [Edit] [Delete]
> Prospect > Qualified > *Proposal > Won
~ *Details ~ Related ~ Activity
## Account details
Name*: Sunny Bakery | Phone: 11 5555 0101
Industry: &lt;Food> | Owner: @Ana Pérez
</pre>
```

| Font | Draws | Sheet at 16 px | File |
| --- | --- | --- | --- |
| Maqueta Pantalla | A Salesforce record page | 720 px wide, 48 px per line | 64 KB |
| Maqueta Chat | A chat message, Slack style | 600 px wide, 26 px per line | 96 KB |
| Maqueta Flow | A flow, Flow Builder style | 720 px wide, 64 px per line | 28 KB |

The dark version of each one is a separate file, `-oscura.woff2`. To try them without writing any code, download
[`index.html`](index.html) and open it: it is one self-contained page, in Spanish.

## What to type

The first character says what each line is. Every line is drawn on its own.

### Maqueta Pantalla

```text
# Account: Sunny Bakery [Edit] [Delete]
> Prospect > Qualified > *Proposal > Won
~ *Details ~ Related ~ Activity
## Account details
Name*: Sunny Bakery | Phone: 11 5555 0101
Industry: <Food> | Owner: @Ana Pérez
Active: [x] | Email opt-in: [ ]
|| Product | Quantity | Price
| Gas oven | 2 | $ 450,000
[Save] [Cancel]
```

- The icon comes from the first word: `Account`, `Opportunity`, `Contact` or `Case`. Any other word gets a generic one.
- Fields are `Label: value`, separated by `|`. `Label*` is required, `<value>` is a picklist, `@value` a lookup and `[x]` a
  checkbox. In the path and the tabs, `*` marks the current one.
- Buttons, links and the current stage take the text `color`, so you can use your client's.
- `font-feature-settings: "ss01"` switches to edit mode and marks empty required fields in red.

### Maqueta Chat

```text
@Support alerts | 10:42
# :alert: Delayed order
The order for *Sunny Bakery* ships _tomorrow afternoon_.
Assigned to @Ana in #deliveries, case `00001234`.
| Customer: Sunny Bakery | Priority: High
- Let the customer know
> I can't open without the oven.
---
[*Take the case] [View in Salesforce] [!Cancel]
~ :clock: Sent by the Delivery alerts flow
+ :eyes: 3 :check: 1 :heart: 12
```

Emoji it draws: `:check:` `:alert:` `:fire:` `:eyes:` `:clock:` `:heart:` `:party:`.

### Maqueta Flow

```text
start: A case is created
get: The customer's account
decision: Is it urgent?
- Yes | No
email: Tell the manager | assign: Normal priority
create: A task for today |
+ | +
update: The case
end
```

- Steps: `start`, `screen`, `get` (or `find`), `create`, `update`, `delete`, `decision`, `assign`, `loop`, `action`, `email`, `wait`,
  `subflow` and `end`. Any other word is drawn as a gray step.
- `-` names the paths, `+` joins them again and `.` marks one that already ended.

## Limits

- Pantalla: up to 4 fields per line, 8 stages, 6 table columns and 3 buttons at the top. Chat: 3 fields per line. Flow: 4
  paths per decision, with no decision inside another.
- Long text does not wrap. It gets cut or runs past its place.
- Table rows and flow paths need all their `|`, even when a cell is empty.
- A regular emoji or a letter from another alphabet breaks the line.
- It is a drawing: fields and buttons can't be clicked.
- Tested in Chrome, Edge, Firefox and Playwright's WebKit. Not tested in Safari on a real Mac or iPhone.

## Build it

You need Python 3.

```bash
git clone https://github.com/jonathanleiva15/maqueta-sans.git
cd maqueta-sans
pip install fonttools brotli
python src/armar.py
```

`src/motor.py` has the shared part and explains how it works; `pantalla.py`, `chat.py` and `flow.py` make each font. The words
for each language sit together as `di('Cuenta', 'Account')`. Code and comments are in Spanish. It also writes `.ttf` files,
in case you want to install them.

## Credits and licenses

- The idea comes from [Mermaid Sans](https://github.com/ericclemmons/mermaid-sans) by Eric Clemmons, a font that draws
  diagrams from text.
- The letters are from [Inter](https://github.com/rsms/inter), [Lato](https://www.latofonts.com/) and
  [IBM Plex Mono](https://github.com/IBM/plex). The demo page uses [Chivo](https://github.com/Omnibus-Type/Chivo).
- Fonts: [SIL Open Font License 1.1](OFL.txt). Code: [MIT](LICENSE).

This is a personal experiment, not affiliated with Salesforce or Slack. All sample data is made up.
