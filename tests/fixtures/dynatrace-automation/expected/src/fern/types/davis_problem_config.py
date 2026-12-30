

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .davis_problem_categories import DavisProblemCategories
from .entity_tags import EntityTags
from .entity_tags_match import EntityTagsMatch


class DavisProblemConfig(UniversalBaseModel):
    entity_tags_match: typing_extensions.Annotated[
        typing.Optional[EntityTagsMatch],
        FieldMetadata(alias="entityTagsMatch"),
        pydantic.Field(alias="entityTagsMatch"),
    ] = None
    entity_tags: typing_extensions.Annotated[
        typing.Optional[EntityTags], FieldMetadata(alias="entityTags"), pydantic.Field(alias="entityTags")
    ] = None
    on_problem_close: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="onProblemClose"), pydantic.Field(alias="onProblemClose")
    ] = None
    categories: DavisProblemCategories
    custom_filter: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="customFilter"), pydantic.Field(alias="customFilter")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
