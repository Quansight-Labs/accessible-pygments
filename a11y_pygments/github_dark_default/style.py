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
    comment = "#9198a1"  # prettylights-syntax-comment
    red = "#ff7b72"  # prettylights-syntax-keyword
    orange = "#ffa657"  # prettylights-syntax-variable
    green = "#7ee787"  # prettylights-syntax-entity-tag
    blue = "#79c0ff"  # prettylights-syntax-constant
    light_blue = "#a5d6ff"  # prettylights-syntax-string
    purple = "#d2a8ff"  # prettylights-syntax-entity
    black = "#f0f6fc"  # fgColor-default


# Not used yet: the colors GitHub uses for diffs
class DiffColors:
    deleted = "#ffdcd7"  # prettylights-syntax-markup-deleted-text
    deleted_background = "#67060c"  # prettylights-syntax-markup-deleted-bg
    inserted = "#aff5b4"  # prettylights-syntax-markup-inserted-text
    inserted_background = "#033a16"  # prettylights-syntax-markup-inserted-bg
    hunk = "#d2a8ff"  # prettylights-syntax-meta-diff-range


class Theme(Style):
    """
    This style mimics the github dark default theme from vs code themes.
    """

    default_style = ""

    background_color = "#0d1117"  # canvas.default
    highlight_color = "#6e768182"  # accent.fg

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
