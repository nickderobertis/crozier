

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .vending_consumer_proto_trusted_genome_policy_policy_type_item import (
    VendingConsumerProtoTrustedGenomePolicyPolicyTypeItem,
)
from .vending_consumer_proto_trusted_genome_policy_target_region import (
    VendingConsumerProtoTrustedGenomePolicyTargetRegion,
)


class VendingConsumerProtoTrustedGenomePolicy(UniversalBaseModel):
    """
    Proto message containing policy related information.
    """

    localized_region_override: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="localizedRegionOverride"),
        pydantic.Field(
            alias="localizedRegionOverride",
            description='Override text for region for special treatment. Override will be used in special cases for example regions are too long to show in UI, the override will be "CA/NV/..." to cut it short. By keeping a region override string we\'ll have more flexibility to adjust what we show on UI. Optional.',
        ),
    ] = None
    """
    Override text for region for special treatment. Override will be used in special cases for example regions are too long to show in UI, the override will be "CA/NV/..." to cut it short. By keeping a region override string we'll have more flexibility to adjust what we show on UI. Optional.
    """

    policy_type: typing_extensions.Annotated[
        typing.Optional[typing.List[VendingConsumerProtoTrustedGenomePolicyPolicyTypeItem]],
        FieldMetadata(alias="policyType"),
        pydantic.Field(alias="policyType", description="Policy type. e.g. Government Endorsed, Apollo Required."),
    ] = None
    """
    Policy type. e.g. Government Endorsed, Apollo Required.
    """

    target_region: typing_extensions.Annotated[
        typing.Optional[typing.List[VendingConsumerProtoTrustedGenomePolicyTargetRegion]],
        FieldMetadata(alias="targetRegion"),
        pydantic.Field(alias="targetRegion", description="Contains target region for the current policy. Optional"),
    ] = None
    """
    Contains target region for the current policy. Optional
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
