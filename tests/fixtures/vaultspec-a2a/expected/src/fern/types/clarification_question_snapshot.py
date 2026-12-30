

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ClarificationQuestionSnapshot(UniversalBaseModel):
    """
    Layer 1 equivalent of ``thread.snapshots.ClarificationQuestionData``.
    """

    id: str
    prompt: str
    kind: str
    required: typing.Optional[bool] = None
    options: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
