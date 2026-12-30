

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TimeZone(UniversalBaseModel):
    """
    ~
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName", description="~")
    ] = None
    """
    ~
    """

    dstsavings: typing.Optional[int] = pydantic.Field(default=None)
    """
    ~
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    raw_offset: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="rawOffset"), pydantic.Field(alias="rawOffset", description="~")
    ] = None
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
