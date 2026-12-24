

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .subcategory_query_params import SubcategoryQueryParams
from .subcategory_thumbnail import SubcategoryThumbnail


class SubcategoryModel(UniversalBaseModel):
    """
    Represents a basic subcategory.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the subcategory.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="The display name of the subcategory."),
    ] = None
    """
    The display name of the subcategory.
    """

    hidden: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether this category should be hidden in client side lists
    """

    search_keywords: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="searchKeywords"),
        pydantic.Field(alias="searchKeywords", description="The search keywords to use for this subcategory"),
    ] = None
    """
    The search keywords to use for this subcategory
    """

    query_params: typing_extensions.Annotated[
        typing.Optional[SubcategoryQueryParams],
        FieldMetadata(alias="queryParams"),
        pydantic.Field(alias="queryParams", description="The parameters we'll use when getting assets"),
    ] = None
    """
    The parameters we'll use when getting assets
    """

    path: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The full path of the subcategory
    """

    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    The index/order of the subcategory in the list
    """

    children: typing.Optional[typing.Dict[str, typing.Optional["SubcategoryModel"]]] = pydantic.Field(default=None)
    """
    The children nested under this subcategory.
    """

    child_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="childCount"),
        pydantic.Field(alias="childCount", description="The number of children"),
    ] = None
    """
    The number of children
    """

    thumbnail: typing.Optional[SubcategoryThumbnail] = pydantic.Field(default=None)
    """
    Optional thumbnail information for the subcategory
    """

    category_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="categoryPath"),
        pydantic.Field(
            alias="categoryPath", description='The taxonomy slug for this subcategory. e.g. "3d__characters"'
        ),
    ] = None
    """
    The taxonomy slug for this subcategory. e.g. "3d__characters"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(SubcategoryModel)
