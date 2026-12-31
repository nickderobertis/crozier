

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .version_object import VersionObject


class UpdateVersionObject(UniversalBaseModel):
    """
    Version object for firmware update, describing current and desired version.
    """

    desired_version: typing_extensions.Annotated[
        typing.Optional[VersionObject], FieldMetadata(alias="desiredVersion"), pydantic.Field(alias="desiredVersion")
    ] = None
    version: typing.Optional[VersionObject] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
