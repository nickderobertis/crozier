

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class FilterOptions(UniversalBaseModel):
    """
    Filter options to be applied on query.
    """

    filter: typing.Optional["Filter"] = pydantic.Field(default=None)
    """
    Generic filter to restrict the search, such as `lang:en`, `site:xyz`.
    """

    object_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="objectType"),
        pydantic.Field(
            alias="objectType",
            description="If object_type is set, only objects of that type are returned. This should correspond to the name of the object that was registered within the definition of schema. The maximum length is 256 characters.",
        ),
    ] = None
    """
    If object_type is set, only objects of that type are returned. This should correspond to the name of the object that was registered within the definition of schema. The maximum length is 256 characters.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .composite_filter import CompositeFilter
from .filter import Filter

update_forward_refs(FilterOptions, CompositeFilter=CompositeFilter, Filter=Filter)
