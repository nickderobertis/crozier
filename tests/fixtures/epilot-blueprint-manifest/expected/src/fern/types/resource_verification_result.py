

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .field_diff import FieldDiff
from .resource_node_type import ResourceNodeType
from .resource_verification_result_failure_context import ResourceVerificationResultFailureContext
from .resource_verification_result_status import ResourceVerificationResultStatus


class ResourceVerificationResult(UniversalBaseModel):
    resource_type: typing.Optional[ResourceNodeType] = None
    resource_name: typing.Optional[str] = None
    source_resource_id: typing.Optional[str] = None
    source_resource_address: typing.Optional[str] = None
    destination_resource_id: typing.Optional[str] = None
    destination_resource_address: typing.Optional[str] = None
    status: typing.Optional[ResourceVerificationResultStatus] = None
    failure_context: typing.Optional[ResourceVerificationResultFailureContext] = pydantic.Field(default=None)
    """
    Explains whether this result is likely downstream of another failed resource.
    """

    failed_dependency_resource_ids: typing.Optional[typing.List[str]] = None
    failed_dependency_resource_names: typing.Optional[typing.List[str]] = None
    failed_dependency_addresses: typing.Optional[typing.List[str]] = None
    field_diffs: typing.Optional[typing.List[FieldDiff]] = None
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
