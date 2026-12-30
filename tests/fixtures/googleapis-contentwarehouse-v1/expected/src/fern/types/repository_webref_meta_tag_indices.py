

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_meta_tag_indices_meta_name import RepositoryWebrefMetaTagIndicesMetaName


class RepositoryWebrefMetaTagIndices(UniversalBaseModel):
    """
    Identifies the source of the Meta Content Tag segment in the Cdoc https://www.w3schools.com/tags/tag_meta.asp
    """

    index: typing.Optional[int] = None
    meta_name: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefMetaTagIndicesMetaName],
        FieldMetadata(alias="metaName"),
        pydantic.Field(alias="metaName"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
