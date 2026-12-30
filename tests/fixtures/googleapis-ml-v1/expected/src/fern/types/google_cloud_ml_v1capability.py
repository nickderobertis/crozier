

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1capability_available_accelerators_item import GoogleCloudMlV1CapabilityAvailableAcceleratorsItem
from .google_cloud_ml_v1capability_type import GoogleCloudMlV1CapabilityType


class GoogleCloudMlV1Capability(UniversalBaseModel):
    available_accelerators: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudMlV1CapabilityAvailableAcceleratorsItem]],
        FieldMetadata(alias="availableAccelerators"),
        pydantic.Field(alias="availableAccelerators", description="Available accelerators for the capability."),
    ] = None
    """
    Available accelerators for the capability.
    """

    type: typing.Optional[GoogleCloudMlV1CapabilityType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
