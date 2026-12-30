

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OceanVolumeDisplayDetails(UniversalBaseModel):
    """
    This message describes display attributes. The attributes which are applicable to OFE not indexing (mustang), should be added in this proto.
    """

    cc_license: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ccLicense"),
        pydantic.Field(
            alias="ccLicense",
            description="The creative commons license specified, Please refer ocean.CreativeCommonsLicenseType.Type for enum values Not exposed in Partner Frontend anymore.",
        ),
    ] = None
    """
    The creative commons license specified, Please refer ocean.CreativeCommonsLicenseType.Type for enum values Not exposed in Partner Frontend anymore.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
