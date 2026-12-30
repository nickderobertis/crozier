

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_answer_suggested_query_category_category import (
    EnterpriseTopazSidekickAnswerSuggestedQueryCategoryCategory,
)


class EnterpriseTopazSidekickAnswerSuggestedQueryCategory(UniversalBaseModel):
    """
    Contains a list of suggested queries for a single category.
    """

    category: typing.Optional[EnterpriseTopazSidekickAnswerSuggestedQueryCategoryCategory] = pydantic.Field(
        default=None
    )
    """
    The query list category.
    """

    is_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isEnabled"),
        pydantic.Field(alias="isEnabled", description="Whether this category is enabled."),
    ] = None
    """
    Whether this category is enabled.
    """

    query: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of suggested queries to show the user.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
