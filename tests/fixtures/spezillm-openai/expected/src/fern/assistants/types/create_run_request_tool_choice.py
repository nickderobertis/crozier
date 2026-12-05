

import typing

from ...types.assistants_named_tool_choice import AssistantsNamedToolChoice
from .create_run_request_tool_choice_zero import CreateRunRequestToolChoiceZero

CreateRunRequestToolChoice = typing.Union[CreateRunRequestToolChoiceZero, AssistantsNamedToolChoice]
