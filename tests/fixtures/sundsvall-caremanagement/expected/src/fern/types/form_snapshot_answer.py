

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FormSnapshotAnswer(UniversalBaseModel):
    """
    The answer given to a field, as it was presented to the applicant.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The option code, when the answer is an enum/option value; null otherwise
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The raw value, when the answer is free text / number / boolean; null otherwise
    """

    display: typing.Optional[str] = pydantic.Field(default=None)
    """
    The human-readable answer text the applicant saw
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
