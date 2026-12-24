from pygments.style import Style
from pygments.token import (
    Comment,
    Error,
    Generic,
    Keyword,
    Literal,
    Name,
    Number,
    Operator,
    Other,
    Punctuation,
    String,
    Text,
)


# Colors from @primer/primitives 11.10.1, assigned as in github-vscode-theme 6.8.0
class Colors:
    comment = "#b7bdc8"  # fgColor-muted, lighter than GitHub's #9198a1
    red = "#ff9492"  # prettylights-syntax-keyword
    orange = "#ffb757"  # prettylights-syntax-variable
    green = "#72f088"  # prettylights-syntax-entity-tag
    blue = "#91cbff"  # prettylights-syntax-constant
    light_blue = "#addcff"  # prettylights-syntax-string
    purple = "#dbb7ff"  # prettylights-syntax-entity
    black = "#ffffff"  # fgColor-default


# Not used yet: the colors GitHub uses for diffs
class DiffColors:
    deleted = "#ffdedb"  # prettylights-syntax-markup-deleted-text
    deleted_background = "#cc1421"  # prettylights-syntax-markup-deleted-bg
    inserted = "#acf7b6"  # prettylights-syntax-markup-inserted-text
    inserted_background = "#007728"  # prettylights-syntax-markup-inserted-bg
    hunk = "#dbb7ff"  # prettylights-syntax-meta-diff-range


class Theme(Style):
    """
    This style mimics the github dark high contrast theme from vs code themes.
    """

    default_style = ""

    background_color = "#010409"  # canvas.default
    highlight_color = "#58a6ff70"  # accent.fg

    styles = {
        Text: Colors.black,  # class:  ''
        Error: Colors.red,  # class: 'err'
        Other: "",  # class 'x'
        Comment: Colors.comment,  # class: 'c'
        Keyword: Colors.red,  # class: 'k'
        Keyword.Constant: Colors.blue,  # class: 'kc'
        # Keyword.Declaration:       "",            # class: 'kd'
        # Keyword.Namespace:         "",            # class: 'kn'
        # Keyword.Pseudo:            "",            # class: 'kp'
        # Keyword.Reserved:          "",            # class: 'kr'
        Keyword.Type: Colors.red,  # class: 'kt'
        Operator: Colors.red,  # class: 'o'
        Operator.Word: Colors.red,  # class: 'ow'
        Punctuation: Colors.black,  # class: 'p'
        Name: Colors.black,  # class: 'n'
        Name.Attribute: Colors.blue,  # class: 'na'
        Name.Builtin: Colors.purple,  # class: 'nb'
        Name.Builtin.Pseudo: Colors.blue,  # class: 'bp'
        Name.Class: Colors.orange,  # class: 'nc'
        Name.Constant: Colors.blue,  # class: 'no'
        Name.Decorator: Colors.purple,  # class: 'nd'
        Name.Entity: Colors.red,  # class: 'ni'
        Name.Exception: Colors.blue,  # class: 'ne'
        Name.Function: Colors.purple,  # class: 'nf'
        Name.Property: Colors.blue,  # class: 'py'
        Name.Label: Colors.orange,  # class: 'nl'
        Name.Namespace: Colors.black,  # class: 'nn'
        # Name.Other:                "",            # class: 'nx'
        Name.Tag: Colors.green,  # class: 'nt'
        Name.Variable: Colors.orange,  # class: 'nv'
        Name.Variable.Magic: Colors.blue,
        # Name.Variable.Class:       "",            # class: 'vc'
        # Name.Variable.Global:      "",            # class: 'vg'
        # Name.Variable.Instance:    "",            # class: 'vi'
        Number: Colors.blue,  # class: 'm'
        # Number.Float:              "",            # class: 'mf'
        # Number.Hex:                "",            # class: 'mh'
        # Number.Integer:            "",            # class: 'mi'
        # Number.Integer.Long:       "",            # class: 'il'
        # Number.Oct:                "",            # class: 'mo'
        Literal: Colors.blue,  # class: 'l'
        # Literal.Date:              "",            # class: 'ld'
        String: Colors.light_blue,  # class: 's'
        String.Backtick: Colors.light_blue,  # class: 'sb'
        # String.Char:               "",            # class: 'sc'
        # String.Doc:                "",            # class: 'sd'
        # String.Double:             "",            # class: 's2'
        # String.Escape:             "",            # class: 'se'
        # String.Heredoc:            "",            # class: 'sh'
        # String.Interpol:           "",            # class: 'si'
        # String.Other:              "",            # class: 'sx'
        String.Regex: Colors.light_blue,  # class: 'sr'
        # String.Single:             "",            # class: 's1'
        String.Symbol: Colors.blue,  # class: 'ss'
        # Generic:                   "",            # class: 'g'
        Generic.Deleted: Colors.blue,  # class: 'gd',
        Generic.Emph: "italic",  # class: 'ge'
        Generic.Error: Colors.red,  # class: 'gr'
        Generic.Heading: Colors.blue,  # class: 'gh'
        Generic.Subheading: Colors.blue,  # class: 'gu'
        # Generic.Inserted:          "",            # class: 'gi'
        # Generic.Output:            "",            # class: 'go'
        # Generic.Prompt:            "",            # class: 'gp'
        Generic.Strong: "bold",  # class: 'gs'
        # Generic.Traceback:         "",            # class: 'gt'
    }
