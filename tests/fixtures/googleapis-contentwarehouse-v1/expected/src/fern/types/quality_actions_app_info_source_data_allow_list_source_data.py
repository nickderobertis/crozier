

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityActionsAppInfoSourceDataAllowListSourceData(UniversalBaseModel):
    """
    Additional signals when the source is ATV's allow list.
    """

    pre_release_mode: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="preReleaseMode"),
        pydantic.Field(
            alias="preReleaseMode",
            description="Whether the app is in the pre-release stage and only available for testing.",
        ),
    ] = None
    """
    Whether the app is in the pre-release stage and only available for testing.
    """

    unknown_app_device_compatibility: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="unknownAppDeviceCompatibility"),
        pydantic.Field(
            alias="unknownAppDeviceCompatibility",
            description="Whether app compatibility is unknown. This field is needed for apps like apple tv that have different package names on different devices. Play Gateway Service (PGS) lookup is needed to validate that the app is available on the user's device. go/app-fulfillment-quality",
        ),
    ] = None
    """
    Whether app compatibility is unknown. This field is needed for apps like apple tv that have different package names on different devices. Play Gateway Service (PGS) lookup is needed to validate that the app is available on the user's device. go/app-fulfillment-quality
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
