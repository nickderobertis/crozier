

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityTimebasedPageType(UniversalBaseModel):
    is_forum_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isForumPage"),
        pydantic.Field(alias="isForumPage", description="Set to true if this page is classified as a forum page."),
    ] = None
    """
    Set to true if this page is classified as a forum page.
    """

    is_page_with_fresh_repeated_dates: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPageWithFreshRepeatedDates"),
        pydantic.Field(
            alias="isPageWithFreshRepeatedDates",
            description="Set to true if this page has a fresh repeated date sequence.",
        ),
    ] = None
    """
    Set to true if this page has a fresh repeated date sequence.
    """

    is_qna_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isQnaPage"),
        pydantic.Field(
            alias="isQnaPage", description="Set to true if this page is classified as a question answers page."
        ),
    ] = None
    """
    Set to true if this page is classified as a question answers page.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
