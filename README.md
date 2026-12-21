<div align = "center">
  <img alt = "project logo" src = "logo.svg" width = "128" />
  <h1>FemtoCrank</h1>

  A simple CSS theme with **high accessibility** and **zero dependencies**.

[![Maturity Badge](https://img.shields.io/badge/maturity-Production-brightgreen)](#none)
[![Discord](https://img.shields.io/discord/846737624960860180?label=Discord%20Server)](https://discord.gg/jhYWWpNJ3v)
[![npm](https://img.shields.io/npm/v/femtocrank)](https://www.npmjs.com/package/femtocrank)
[![License](https://img.shields.io/npm/l/femtocrank)](LICENSE)

</div>

Add `style.css` to a page and semantic HTML (headers, navigation, sections, forms, tables and dialogs) gets an accessible, high-contrast look, with a few utility classes for layouts. Add `dark.css` as well to follow the system dark mode. No JavaScript framework or build step needed.

* **npm:** [femtocrank](https://www.npmjs.com/package/femtocrank)
* **Blog post:** [Why do I use the same colors for everything?](https://blog.jread.com/posts/why-do-i-use-dee3e7/)

## Screenshots

### Demo page

![Demo page](var/marketing/screenshots/home.png)

The FemtoCrank demo page, with the header navigation, sections and typography styled by plain semantic HTML and one stylesheet. No JavaScript framework or build step is needed.

### Forms

![Forms](var/marketing/screenshots/forms.png)

Text inputs, selects, checkboxes, radios and buttons with clear labels, visible focus rings and high-contrast borders, so forms stay easy to read and use from the keyboard.

### Tables

![Tables](var/marketing/screenshots/tables.png)

Data tables with bordered and row-hover styles inside titled sections, for admin and list pages that need to stay readable at a glance.

### Cards

![Cards](var/marketing/screenshots/cards.png)

Card layouts for grouping related content and actions into a responsive grid.

### Sidebar app layout

![Sidebar app layout](var/marketing/screenshots/sidebar-app.png)

An application layout with a toggleable sidebar, giving larger apps a consistent navigation shell without extra dependencies.

### Login

![Login](var/marketing/screenshots/login.png)

A centred sign-in form built from the same form controls, ready to drop into any app.

### Dark mode

![Dark mode](var/marketing/screenshots/home-dark.png)

The same demo page in dark mode. FemtoCrank follows the system colour scheme automatically, keeping the same accessible contrast in both themes.

### Forms in dark mode

![Forms in dark mode](var/marketing/screenshots/forms-dark.png)

Form controls in dark mode, with focus rings and borders that stay clearly visible against the darker background.

Screenshots use fictional test data and are regenerated with `make screenshots`
(see [`var/marketing/screenshots`](var/marketing/screenshots/README.md)).

## Getting started

Install from npm:

```bash
npm install femtocrank
```

Then link the stylesheets in your page's `<head>`. `dark.css` is optional; leave it out for a light-only theme.

```html
<link rel = "stylesheet" href = "node_modules/femtocrank/style.css" />
<link rel = "stylesheet" href = "node_modules/femtocrank/dark.css" />
```

The pages in [`tests/`](tests/) show every component with the markup it expects, and [`index.html`](index.html) is the demo page shown above.

## Color scheme

### Light mode

![Color scheme](var/marketing/screenshots/color-scheme.png)

Every theme colour is a CSS custom property, shown here as labelled swatches grouped by purpose, such as status colours, buttons and surfaces. Override a variable to retheme an app without touching the rest of the stylesheet.

### Dark mode

![Color scheme in dark mode](var/marketing/screenshots/color-scheme-dark.png)

The same colour variables in dark mode, where dark.css redefines them so every component switches together.

The page background is `#dee3e7`; the [blog post](https://blog.jread.com/posts/why-do-i-use-dee3e7/) explains why the same colours are used everywhere. Open [`tests/color-scheme.html`](tests/color-scheme.html) to see every variable, and [`tests/contrast.html`](tests/contrast.html) to check text and background pairs side by side.

## Development

You need Node.js and `make`.

```bash
make lint          # stylelint and html-validate
make test          # unit tests (make tests also works)
make screenshots   # regenerate the README screenshots (needs repo-helper)
```

CI runs `make lint` and `make test` on pushes to `main` and `next` and on pull requests. Install [pre-commit](https://pre-commit.com/) and run `pre-commit install` to run the same checks, plus a conventional commit message check, before each commit. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to contribute.

## License

FemtoCrank is licensed under the [GNU Affero General Public License v3.0](LICENSE).
