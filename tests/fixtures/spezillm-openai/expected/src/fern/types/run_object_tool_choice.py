

import typing

from .assistants_named_tool_choice import AssistantsNamedToolChoice
from .run_object_tool_choice_zero import RunObjectToolChoiceZero

RunObjectToolChoice = typing.Union[RunObjectToolChoiceZero, AssistantsNamedToolChoice]
