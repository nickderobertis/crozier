

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiLegacyFields(UniversalBaseModel):
    """
    Fields used in legacy applications. Useful for joining legacy and new data streams. Most applications should not care about these fields.
    """

    mobile_owner_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mobileOwnerId"),
        pydantic.Field(
            alias="mobileOwnerId",
            description="Mobile obfuscated gaia id. This is the same gaia id in metadata.owner_id, but obfuscated with the legacy mobile obfuscator.",
        ),
    ] = None
    """
    Mobile obfuscated gaia id. This is the same gaia id in metadata.owner_id, but obfuscated with the legacy mobile obfuscator.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
