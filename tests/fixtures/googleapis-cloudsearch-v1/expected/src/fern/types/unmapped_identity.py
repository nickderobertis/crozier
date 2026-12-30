

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .principal import Principal
from .unmapped_identity_resolution_status_code import UnmappedIdentityResolutionStatusCode


class UnmappedIdentity(UniversalBaseModel):
    external_identity: typing_extensions.Annotated[
        typing.Optional[Principal],
        FieldMetadata(alias="externalIdentity"),
        pydantic.Field(alias="externalIdentity", description="The resource name for an external user."),
    ] = None
    """
    The resource name for an external user.
    """

    resolution_status_code: typing_extensions.Annotated[
        typing.Optional[UnmappedIdentityResolutionStatusCode],
        FieldMetadata(alias="resolutionStatusCode"),
        pydantic.Field(alias="resolutionStatusCode", description="The resolution status for the external identity."),
    ] = None
    """
    The resolution status for the external identity.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
