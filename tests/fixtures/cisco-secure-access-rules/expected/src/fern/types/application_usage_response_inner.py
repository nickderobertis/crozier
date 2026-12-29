

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_usage_response_inner_used_by import ApplicationUsageResponseInnerUsedBy


class ApplicationUsageResponseInner(UniversalBaseModel):
    """
    The information about the application usage.
    """

    application_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="applicationId"),
        pydantic.Field(alias="applicationId", description="The ID of the application."),
    ] = None
    """
    The ID of the application.
    """

    used_by: typing_extensions.Annotated[
        typing.Optional[ApplicationUsageResponseInnerUsedBy],
        FieldMetadata(alias="usedBy"),
        pydantic.Field(alias="usedBy"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
