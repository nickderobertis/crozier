

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VipServiceApproval(UniversalBaseModel):
    """
    The approval status of a Service on a specific device.
    """

    approved: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates whether the Service is approved on the device.
    """

    auto_approved: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="autoApproved"),
        pydantic.Field(
            alias="autoApproved", description="Indicates whether the Service was auto-approved by an auto-approver."
        ),
    ] = None
    """
    Indicates whether the Service was auto-approved by an auto-approver.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
