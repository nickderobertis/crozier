

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_id import ApplicationId


class ApplicationListRequest(UniversalBaseModel):
    """
    The properties for the application list.
    """

    application_list_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="applicationListName"),
        pydantic.Field(alias="applicationListName", description="The descriptive label for the application list."),
    ]
    """
    The descriptive label for the application list.
    """

    is_default: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isDefault"),
        pydantic.Field(
            alias="isDefault", description="Specifies whether the application list is the default application list."
        ),
    ]
    """
    Specifies whether the application list is the default application list.
    """

    application_ids: typing_extensions.Annotated[
        typing.List[ApplicationId],
        FieldMetadata(alias="applicationIds"),
        pydantic.Field(alias="applicationIds", description="The list of IDs for the applications."),
    ]
    """
    The list of IDs for the applications.
    """

    application_category_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="applicationCategoryIds"),
        pydantic.Field(alias="applicationCategoryIds", description="The list of IDs for the application categories."),
    ] = None
    """
    The list of IDs for the application categories.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
