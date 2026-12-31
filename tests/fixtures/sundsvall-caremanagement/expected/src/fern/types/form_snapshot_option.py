

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class FormSnapshotOption(UniversalBaseModel):
    """
    An option as presented to the applicant.
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The option code (machine value)
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    The option label the applicant saw
    """

    selected: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the applicant selected this option
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
