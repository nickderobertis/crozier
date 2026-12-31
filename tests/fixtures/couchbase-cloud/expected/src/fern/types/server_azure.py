

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .azure_instances import AzureInstances
from .azure_volume_types import AzureVolumeTypes


class ServerAzure(UniversalBaseModel):
    instance_size: typing_extensions.Annotated[
        AzureInstances, FieldMetadata(alias="instanceSize"), pydantic.Field(alias="instanceSize")
    ]
    volume_type: typing_extensions.Annotated[
        AzureVolumeTypes, FieldMetadata(alias="volumeType"), pydantic.Field(alias="volumeType")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
