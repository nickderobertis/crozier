

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_name_info import RepositoryWebrefNameInfo


class RepositoryWebrefGlobalNameInfo(UniversalBaseModel):
    """
    Groups together the NameInfo for all variants of a given name. The variants of a name have the same normalized string, but they have a different original string and/or a different language/region. Example: For the name "apple", there may be variants such as "apple|en", "apple|en|US", "apple|de", "Apple|en"...
    """

    normalized_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="normalizedName"),
        pydantic.Field(alias="normalizedName", description="The normalized name."),
    ] = None
    """
    The normalized name.
    """

    variant_info: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefNameInfo]],
        FieldMetadata(alias="variantInfo"),
        pydantic.Field(
            alias="variantInfo",
            description="All the variants of this name together with associated information such as score, sources, etc.",
        ),
    ] = None
    """
    All the variants of this name together with associated information such as score, sources, etc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
