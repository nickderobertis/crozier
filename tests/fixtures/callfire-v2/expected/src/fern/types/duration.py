

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Duration(UniversalBaseModel):
    """
    ~
    """

    millis: typing.Optional[int] = pydantic.Field(default=None)
    """
    ~
    """

    standard_days: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="standardDays"), pydantic.Field(alias="standardDays", description="~")
    ] = None
    """
    ~
    """

    standard_hours: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="standardHours"),
        pydantic.Field(alias="standardHours", description="~"),
    ] = None
    """
    ~
    """

    standard_minutes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="standardMinutes"),
        pydantic.Field(alias="standardMinutes", description="~"),
    ] = None
    """
    ~
    """

    standard_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="standardSeconds"),
        pydantic.Field(alias="standardSeconds", description="~"),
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
