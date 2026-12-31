

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .automation_status_errors_item import AutomationStatusErrorsItem


class AutomationStatus(UniversalBaseModel):
    """
    Automation status
    """

    errors: typing.Optional[typing.List[AutomationStatusErrorsItem]] = pydantic.Field(default=None)
    """
    List of errors.
    """

    operating_status: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="operatingStatus"),
        pydantic.Field(alias="operatingStatus", description="String indicating if the status is success or failure."),
    ] = None
    """
    String indicating if the status is success or failure.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
