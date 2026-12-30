

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1access_control_action_operation_type import (
    GoogleCloudContentwarehouseV1AccessControlActionOperationType,
)
from .google_iam_v1policy import GoogleIamV1Policy


class GoogleCloudContentwarehouseV1AccessControlAction(UniversalBaseModel):
    """
    Represents the action responsible for access control list management operations.
    """

    operation_type: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1AccessControlActionOperationType],
        FieldMetadata(alias="operationType"),
        pydantic.Field(alias="operationType", description="Identifies the type of operation."),
    ] = None
    """
    Identifies the type of operation.
    """

    policy: typing.Optional[GoogleIamV1Policy] = pydantic.Field(default=None)
    """
    Represents the new policy from which bindings are added, removed or replaced based on the type of the operation. the policy is limited to a few 10s of KB.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
