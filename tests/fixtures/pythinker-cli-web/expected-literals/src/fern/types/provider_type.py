

import typing

ProviderType = typing.Union[
    typing.Literal[
        "pythinker",
        "openai_legacy",
        "openai_responses",
        "anthropic",
        "google_genai",
        "gemini",
        "vertexai",
        "_echo",
        "_scripted_echo",
        "_chaos",
    ],
    typing.Any,
]
