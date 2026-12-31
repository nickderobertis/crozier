

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .update_auth_object import UpdateAuthObject
from .update_version_object import UpdateVersionObject
from .version_object import VersionObject


class UpdateDataObject(UniversalBaseModel):
    """
    Data object for firmware update
    """

    auth: UpdateAuthObject
    current_version: typing_extensions.Annotated[
        VersionObject, FieldMetadata(alias="currentVersion"), pydantic.Field(alias="currentVersion")
    ]
    thumbprint: typing.Optional[str] = pydantic.Field(default=None)
    """
    Thumbprint of the certificate. This should be a SHA-256 hash in Base64 encoded format.
    """

    update: UpdateVersionObject

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
