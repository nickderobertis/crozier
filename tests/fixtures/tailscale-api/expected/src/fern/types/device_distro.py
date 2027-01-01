

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DeviceDistro(UniversalBaseModel):
    """
    distro provides details of the operating system distribution, if available.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The operating system distribution that the device is running.
    """

    version: typing.Optional[str] = pydantic.Field(default=None)
    """
    The operating system distribution version that the device is running.
    """

    code_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="codeName"),
        pydantic.Field(
            alias="codeName", description="The operating system distribution code name that the device is running."
        ),
    ] = None
    """
    The operating system distribution code name that the device is running.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
