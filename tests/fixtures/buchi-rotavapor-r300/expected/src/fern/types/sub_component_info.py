

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SubComponentInfo(UniversalBaseModel):
    """
    Information every device provides.
    """

    model: typing.Optional[str] = pydantic.Field(default=None)
    """
    Device Model.
    """

    serial: typing.Optional[str] = pydantic.Field(default=None)
    """
    Serial Number.
    """

    article: typing.Optional[str] = pydantic.Field(default=None)
    """
    Firmware article Number.
    """

    firmware: typing.Optional[str] = pydantic.Field(default=None)
    """
    Firmware version.
    """

    operating_time_counter: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="operatingTimeCounter"),
        pydantic.Field(alias="operatingTimeCounter", description="Total power on hours."),
    ] = None
    """
    Total power on hours.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
