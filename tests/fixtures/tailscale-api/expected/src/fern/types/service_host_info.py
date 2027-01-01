

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .service_host_info_approval_level import ServiceHostInfoApprovalLevel


class ServiceHostInfo(UniversalBaseModel):
    """
    An information summary for a device hosting a Service.
    """

    stable_node_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stableNodeID"),
        pydantic.Field(alias="stableNodeID", description="The preferred identifier for a device."),
    ] = None
    """
    The preferred identifier for a device.
    """

    approval_level: typing_extensions.Annotated[
        typing.Optional[ServiceHostInfoApprovalLevel],
        FieldMetadata(alias="approvalLevel"),
        pydantic.Field(alias="approvalLevel", description="The approval level of the device hosting the Service."),
    ] = None
    """
    The approval level of the device hosting the Service.
    """

    configured: typing.Optional[str] = pydantic.Field(default=None)
    """
    The configuration status of the device hosting the Service.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
