

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_usage_response_inner_used_by_application_lists_inner import (
    ApplicationUsageResponseInnerUsedByApplicationListsInner,
)


class ApplicationUsageResponseInnerUsedBy(UniversalBaseModel):
    """
    The properties of the application lists that include the applications.
    """

    application_lists: typing_extensions.Annotated[
        typing.Optional[typing.List[ApplicationUsageResponseInnerUsedByApplicationListsInner]],
        FieldMetadata(alias="applicationLists"),
        pydantic.Field(alias="applicationLists", description="The list of application list information."),
    ] = None
    """
    The list of application list information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
