

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiEdgeKeyInfoExtensionData(UniversalBaseModel):
    gdata_compatibility_extension_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gdataCompatibilityExtensionId"),
        pydantic.Field(
            alias="gdataCompatibilityExtensionId",
            description="The GDataCompatibilityExtension will (temporarily) return mobile_owner_id for profile containers.",
        ),
    ] = None
    """
    The GDataCompatibilityExtension will (temporarily) return mobile_owner_id for profile containers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
