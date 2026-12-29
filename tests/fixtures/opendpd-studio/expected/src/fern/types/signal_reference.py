

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .signal_reference_kind import SignalReferenceKind


class SignalReference(UniversalBaseModel):
    """
    What the evaluated signal was compared against.
    """

    description: str
    gain_rule: typing.Optional[str] = None
    gain_value: typing.Optional[float] = None
    kind: SignalReferenceKind

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
