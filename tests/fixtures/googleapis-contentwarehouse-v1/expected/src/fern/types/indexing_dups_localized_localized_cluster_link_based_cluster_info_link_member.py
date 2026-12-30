

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_dups_localized_localized_cluster_link_based_cluster_info_link_member_annotation_source import (
    IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkMemberAnnotationSource,
)


class IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkMember(UniversalBaseModel):
    annotation_source: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterLinkBasedClusterInfoLinkMemberAnnotationSource],
        FieldMetadata(alias="annotationSource"),
        pydantic.Field(alias="annotationSource"),
    ] = None
    language_code: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="languageCode"), pydantic.Field(alias="languageCode")
    ] = None
    url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
