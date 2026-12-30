

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialGraphWireProtoPeopleapiAffinityMetadataCloudDeviceDataInfo(UniversalBaseModel):
    device_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="deviceScore"),
        pydantic.Field(alias="deviceScore", description="The partial affinity score only counting device features."),
    ] = None
    """
    The partial affinity score only counting device features.
    """

    is_device_data_known: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDeviceDataKnown"),
        pydantic.Field(
            alias="isDeviceDataKnown",
            description="Whether device data about this candidate were available in the cloud.",
        ),
    ] = None
    """
    Whether device data about this candidate were available in the cloud.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
