

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AwsAccountPermissions(UniversalBaseModel):
    cloud_watch_agent_role: typing_extensions.Annotated[
        str, FieldMetadata(alias="cloudWatchAgentRole"), pydantic.Field(alias="cloudWatchAgentRole")
    ]
    ebs_csi_controller_role: typing_extensions.Annotated[
        str, FieldMetadata(alias="ebsCsiControllerRole"), pydantic.Field(alias="ebsCsiControllerRole")
    ]
    karpenter_controller_role: typing_extensions.Annotated[
        str, FieldMetadata(alias="karpenterControllerRole"), pydantic.Field(alias="karpenterControllerRole")
    ]
    rescale_eks_cluster_role: typing_extensions.Annotated[
        str, FieldMetadata(alias="rescaleEksClusterRole"), pydantic.Field(alias="rescaleEksClusterRole")
    ]
    rescale_eks_node_role: typing_extensions.Annotated[
        str, FieldMetadata(alias="rescaleEksNodeRole"), pydantic.Field(alias="rescaleEksNodeRole")
    ]
    rescale_infrastructure_manager_role: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="rescaleInfrastructureManagerRole"),
        pydantic.Field(alias="rescaleInfrastructureManagerRole"),
    ]
    rescale_api_role: typing_extensions.Annotated[
        str, FieldMetadata(alias="rescaleApiRole"), pydantic.Field(alias="rescaleApiRole")
    ]
    rescale_service_role: typing_extensions.Annotated[
        str, FieldMetadata(alias="rescaleServiceRole"), pydantic.Field(alias="rescaleServiceRole")
    ]
    vpc_cni_role: typing_extensions.Annotated[
        str, FieldMetadata(alias="vpcCniRole"), pydantic.Field(alias="vpcCniRole")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
