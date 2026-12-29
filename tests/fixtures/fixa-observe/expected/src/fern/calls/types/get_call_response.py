

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.call_with_includes import CallWithIncludes


class GetCallResponse(UniversalBaseModel):
    success: bool = pydantic.Field()
    """
    whether the call was retrieved successfully
    """

    call: CallWithIncludes = pydantic.Field()
    """
    the retrieved call data, or null if not found
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL to the call in the dashboard
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
