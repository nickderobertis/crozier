

import typing

AttributeContentType = typing.Union[
    typing.Literal[
        "string",
        "text",
        "integer",
        "boolean",
        "float",
        "date",
        "time",
        "datetime",
        "secret",
        "file",
        "credential",
        "codeblock",
        "object",
        "resource",
    ],
    typing.Any,
]
