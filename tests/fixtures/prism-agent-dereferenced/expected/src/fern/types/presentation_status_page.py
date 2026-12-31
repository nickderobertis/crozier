

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .presentation_status import PresentationStatus


class PresentationStatusPage(UniversalBaseModel):
    contents: typing.Optional[typing.List[PresentationStatus]] = pydantic.Field(default=None)
    """
    A sequence of Presentation objects.
    """

    self_: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="self"),
        pydantic.Field(alias="self", description="The reference to the presentation collection itself."),
    ]
    """
    The reference to the presentation collection itself.
    """

    kind: str = pydantic.Field()
    """
    The type of object returned. In this case a `Collection`.
    """

    page_of: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="pageOf"),
        pydantic.Field(alias="pageOf", description="Page number within the context of paginated response."),
    ]
    """
    Page number within the context of paginated response.
    """

    next: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL of the next page (if available)
    """

    previous: typing.Optional[str] = pydantic.Field(default=None)
    """
    URL of the previous page (if available)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
