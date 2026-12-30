

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .compute_configuration import ComputeConfiguration
from .network_configuration import NetworkConfiguration
from .storage_configuration import StorageConfiguration


class HtcRegionConfiguration(UniversalBaseModel):
    workspace_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workspaceId"), pydantic.Field(alias="workspaceId")
    ] = None
    cloud_account_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="cloudAccountId"), pydantic.Field(alias="cloudAccountId")
    ] = None
    region: typing.Optional[str] = None
    network_configuration: typing_extensions.Annotated[
        typing.Optional[NetworkConfiguration],
        FieldMetadata(alias="networkConfiguration"),
        pydantic.Field(alias="networkConfiguration"),
    ] = None
    compute_configuration: typing_extensions.Annotated[
        typing.Optional[typing.List[ComputeConfiguration]],
        FieldMetadata(alias="computeConfiguration"),
        pydantic.Field(alias="computeConfiguration"),
    ] = None
    storage_configuration: typing_extensions.Annotated[
        StorageConfiguration, FieldMetadata(alias="storageConfiguration"), pydantic.Field(alias="storageConfiguration")
    ]
    status: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
