

import typing

OpenAiFilePurpose = typing.Union[
    typing.Literal[
        "assistants", "assistants_output", "batch", "batch_output", "fine-tune", "fine-tune-results", "vision"
    ],
    typing.Any,
]
