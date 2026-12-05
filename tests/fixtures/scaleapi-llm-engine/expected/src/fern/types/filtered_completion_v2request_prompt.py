

import typing

from .prompt import Prompt
from .prompt1 import Prompt1

FilteredCompletionV2RequestPrompt = typing.Union[
    str, typing.List[str], typing.Optional[Prompt], typing.Optional[Prompt1]
]
