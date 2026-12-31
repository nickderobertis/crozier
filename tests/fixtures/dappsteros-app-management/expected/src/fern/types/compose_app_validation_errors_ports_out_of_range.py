

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ComposeAppValidationErrorsPortsOutOfRange(UniversalBaseModel):
    """
    This is one of the `ComposeAppValidationErrors` that can be included in the response body of compose app installation.
    """

    ports_out_of_range: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
