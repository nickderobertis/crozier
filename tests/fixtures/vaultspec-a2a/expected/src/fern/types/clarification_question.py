

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .clarification_kind import ClarificationKind


class ClarificationQuestion(UniversalBaseModel):
    """
    One bounded question inside a clarification request.

    ``options`` belongs to ``choice`` and only to ``choice``: a text question
    carrying options would advertise a constraint the answer path does not
    enforce, and a choice without options would offer nothing to choose. Both are
    refused at construction rather than tolerated and interpreted downstream.
    """

    id: str
    prompt: str
    kind: ClarificationKind
    options: typing.Optional[typing.List[str]] = None
    required: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
