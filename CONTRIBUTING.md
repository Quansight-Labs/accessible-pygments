# Contributing to accessible pygments themes

Welcome! And thanks for taking your time to contribute to this project 🤩

- [Contributing to accessible pygments themes](#contributing-to-accessible-pygments-themes)
  - [Submit an issue 📬](#submit-an-issue-)
  - [Contributing to this package](#contributing-to-this-package)
    - [Pre-requisites 📦](#pre-requisites-)
    - [Creating your development environment 👩🏻‍💻 👨🏼‍💻](#creating-your-development-environment--)
    - [Running the tests](#running-the-tests)
    - [Rendering the HTML examples](#rendering-the-html-examples)
    - [Linting and formatting](#linting-and-formatting)
  - [Adding a new theme 🎨](#adding-a-new-theme-)
    - [Where to add a new theme 👩🏼‍🎨](#where-to-add-a-new-theme-)
    - [Customize your `style.py` file](#customize-your-stylepy-file)
    - [Visualize and debug your theme](#visualize-and-debug-your-theme)
    - [Generate the documentation](#generate-the-documentation)
    - [Create a Pull Request](#create-a-pull-request)

## Submit an issue 📬

Please share your thoughts on fixes and features [in the issue tracker](https://github.com/Quansight-Labs/accessible-pygments/issues).
When doing so, add a clear description, and provide as much information as possible about your environment.

## Contributing to this package

### Pre-requisites 📦

You will need to have the following installed locally:

- `git`
- Python >= 3.11
- [hatch](https://hatch.pypa.io/)

### Creating your development environment 👩🏻‍💻 👨🏼‍💻

1. Fork this repository to your GitHub account, then clone it to your local machine:

   ```bash
    git clone https://github.com/<your-username>/accessible-pygments.git
   ```

   Remember that this fork is a copy of the repository and any changes in it don't affect the original one.

2. From here you can create your local environments with hatch:

   ```bash
    hatch env create
   ```

3. You can verify that the environment was created successfully by running:

   ```console
    $ hatch env show
   ┏━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━┓
   ┃ Name    ┃ Type    ┃ Features     ┃ Scripts           ┃
   ┡━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━┩
   │ default │ virtual │              │                   │
   ├─────────┼─────────┼──────────────┼───────────────────┤
   │ dev     │ virtual │ dev          │ check_theme_docs  │
   │         │         │              │ lint              │
   │         │         │              │ render_html       │
   │         │         │              │ update_theme_docs │
   ├─────────┼─────────┼──────────────┼───────────────────┤
   │ test    │ virtual │ tests        │ tests             │
   └─────────┴─────────┴──────────────┴───────────────────┘
   ```

### Running the tests

You can run the tests directly with hatch:

```bash
hatch run test:tests
```

### Rendering the HTML examples

You can generate individual HTML files for each of the themes included in `accessible_pygments` by running:

```bash
hatch run dev:render_html
```

This will add the HTML files under `docs/_build` for each supported theme.
Open `docs/index.html` in your browser to see them all in the demo page. This is the same page that we publish and use for the PR previews.

### Linting and formatting

We use several linters and formatters to ensure the code is consistent and clean.
You can run this with:

```bash
hatch run dev:lint
```

## Adding a new theme 🎨

### Where to add a new theme 👩🏼‍🎨

Each theme has its own folder in `a11y_pygments`:

```text
├── a11y_pygments
│   ├── a11y_dark
│   │   ├── __init__.py
│   │   ├── style.py
│   │   ├── README.md     (generated)
│   │   ├── images        (generated)
```

To add a new theme:

1. Create a folder with the name of your theme in snake case, like `white_cats`, with an empty `__init__.py` file.
2. Add a `style.py` file to the folder, as described in the next section.
3. Register your theme in the `[project.entry-points."pygments.styles"]` section of `pyproject.toml`:

   ```toml
   white-cats = "a11y_pygments.white_cats.style:Theme"
   ```

4. [Generate the documentation](#generate-the-documentation).

To update an existing theme, edit its `style.py` file and then generate the documentation.

### Customize your `style.py` file

You can use one of our existing themes as a base. This file needs to define a class named `Theme` with your colors and rules.
Describe your theme in the docstring of the class, as it is used in the theme README.
If you are porting a theme or color palette developed elsewhere, please acknowledge your sources there.

> **NOTE** 📝
> Please define all the raw colors in the `Colors` class and use them in the rules section.
> The contrast table in the theme README is generated from this class.

### Visualize and debug your theme

While working on your theme, it might be helpful to generate example HTML files with the following command:

```bash
hatch run dev:render_html
```

The HTML files are generated from the sample source code files in `scripts/samples`, and saved in `docs/_build/<your-theme>`.
You can also open `docs/index.html` in your browser to see all the languages at the same time.

### Generate the documentation

Once you are happy with your theme, run:

```bash
hatch run dev:update_theme_docs your_theme_module_name
```

This will:

- create the theme README, with its description and a table of contrast ratios,
- take a screenshot of the theme and save it in its `images` folder,
- add the theme to the AAA or AA list in the [main README](README.md), based on its lowest contrast ratio,
- add the theme to the dropdown of the demo page.

The command fails if any text color has a contrast below 4.5:1 (WCAG AA) against the background.

If your theme is color-blind friendly, you can add a note after its link in the main README.
Notes are kept when the list is generated again.

To check that everything is up to date, as we do in CI, run:

```bash
hatch run dev:check_theme_docs
```

### Create a Pull Request

Once you have added and verified your theme you should be ready to open a Pull Request 👏🏻
