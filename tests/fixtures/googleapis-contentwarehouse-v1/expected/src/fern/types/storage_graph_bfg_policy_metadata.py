

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ke_governance_typed_regions import KeGovernanceTypedRegions
from .storage_graph_bfg_lms_policy_metadata import StorageGraphBfgLmsPolicyMetadata
from .storage_graph_bfg_policy_metadata_policy_source_type import StorageGraphBfgPolicyMetadataPolicySourceType
from .storage_graph_bfg_rwj_policy_metadata import StorageGraphBfgRwjPolicyMetadata
from .storage_graph_bfg_ump_policy_metadata import StorageGraphBfgUmpPolicyMetadata


class StorageGraphBfgPolicyMetadata(UniversalBaseModel):
    """
    Metadata about data governance policies. For more context, see go/ke-triple-dg-policy-and-metadata. If any attribute is not set, then there's no specific restrictions associated with the missing attribute. For example, if `availability_start_timestamp` is not set, the data won't be embargoed automatically; if `availability_end_timestamp` is not set, they won't expire automatically. LINT.IfChange
    """

    availability_end_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="availabilityEndTimestamp"),
        pydantic.Field(
            alias="availabilityEndTimestamp",
            description="Timestamp after which data with this policy cannot be used. This value must be strictly larger/later than availability_start_time, if both are set.",
        ),
    ] = None
    """
    Timestamp after which data with this policy cannot be used. This value must be strictly larger/later than availability_start_time, if both are set.
    """

    availability_start_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="availabilityStartTimestamp"),
        pydantic.Field(
            alias="availabilityStartTimestamp",
            description="Timestamp before which data with this policy cannot be used. This value must be strictly smaller/earlier than availability_end_time, if both are set.",
        ),
    ] = None
    """
    Timestamp before which data with this policy cannot be used. This value must be strictly smaller/earlier than availability_end_time, if both are set.
    """

    legal_allowed_regions: typing_extensions.Annotated[
        typing.Optional[typing.List[KeGovernanceTypedRegions]],
        FieldMetadata(alias="legalAllowedRegions"),
        pydantic.Field(
            alias="legalAllowedRegions",
            description="List of regions in which the data with this policy is allowed to be used, while the data need to be removed in all regions outside this list according to legal request. This field should be used when the data is only allowed in a few regions and it is inconvenient to enumerate all of the regions in `legal_removal_regions` field. `legal_allowed_regions` and `legal_removal_region` together should include all possible regions, setting one field implies the other. Please set only one of them so the other field's values are implied. See details: http://go/ke-allowed-countries-policy-1p WARNING: This field is for legal purposes only. Please do not populate it without consulting ke-data-governance@.",
        ),
    ] = None
    """
    List of regions in which the data with this policy is allowed to be used, while the data need to be removed in all regions outside this list according to legal request. This field should be used when the data is only allowed in a few regions and it is inconvenient to enumerate all of the regions in `legal_removal_regions` field. `legal_allowed_regions` and `legal_removal_region` together should include all possible regions, setting one field implies the other. Please set only one of them so the other field's values are implied. See details: http://go/ke-allowed-countries-policy-1p WARNING: This field is for legal purposes only. Please do not populate it without consulting ke-data-governance@.
    """

    legal_removal_regions: typing_extensions.Annotated[
        typing.Optional[typing.List[KeGovernanceTypedRegions]],
        FieldMetadata(alias="legalRemovalRegions"),
        pydantic.Field(
            alias="legalRemovalRegions",
            description="List of regions in which the data with this policy need to be removed according to legal request. WARNING: This field is for legal purposes only. Please do not populate it without consulting ke-data-governance@.",
        ),
    ] = None
    """
    List of regions in which the data with this policy need to be removed according to legal request. WARNING: This field is for legal purposes only. Please do not populate it without consulting ke-data-governance@.
    """

    lms_policy_metadata: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgLmsPolicyMetadata],
        FieldMetadata(alias="lmsPolicyMetadata"),
        pydantic.Field(
            alias="lmsPolicyMetadata",
            description="Policy metadata fields for LMS data. Only expected to be used by LMS providers -- please consult ke-data-governance@ before populating this field.",
        ),
    ] = None
    """
    Policy metadata fields for LMS data. Only expected to be used by LMS providers -- please consult ke-data-governance@ before populating this field.
    """

    policy_data_scope_keys: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="policyDataScopeKeys"),
        pydantic.Field(
            alias="policyDataScopeKeys",
            description="This triple is protected by the policies with PolicyDataScope identified by these global unique ids.",
        ),
    ] = None
    """
    This triple is protected by the policies with PolicyDataScope identified by these global unique ids.
    """

    policy_source_type: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgPolicyMetadataPolicySourceType],
        FieldMetadata(alias="policySourceType"),
        pydantic.Field(
            alias="policySourceType",
            description="Policy metadata are VERTICAL by default. Vertical policy makers / providers does not need to set this field explicitly.",
        ),
    ] = None
    """
    Policy metadata are VERTICAL by default. Vertical policy makers / providers does not need to set this field explicitly.
    """

    rwj_policy_metadata: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgRwjPolicyMetadata],
        FieldMetadata(alias="rwjPolicyMetadata"),
        pydantic.Field(
            alias="rwjPolicyMetadata",
            description="Policy metadata fields for Real World Journey (RWJ) data. Only expected to be used by RWJ providers -- please consult ke-data-governance@ before populating this field.",
        ),
    ] = None
    """
    Policy metadata fields for Real World Journey (RWJ) data. Only expected to be used by RWJ providers -- please consult ke-data-governance@ before populating this field.
    """

    ump_policy_metadata: typing_extensions.Annotated[
        typing.Optional[StorageGraphBfgUmpPolicyMetadata],
        FieldMetadata(alias="umpPolicyMetadata"),
        pydantic.Field(
            alias="umpPolicyMetadata",
            description="Policy metadata fields for UMP data. Only expected to be used by UMP providers -- please consult ke-data-governance@ before populating this field.",
        ),
    ] = None
    """
    Policy metadata fields for UMP data. Only expected to be used by UMP providers -- please consult ke-data-governance@ before populating this field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
