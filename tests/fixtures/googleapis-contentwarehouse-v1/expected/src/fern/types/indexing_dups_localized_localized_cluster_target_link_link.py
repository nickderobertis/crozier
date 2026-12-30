

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_dups_localized_localized_cluster_target_link_link_annotation_source_info import (
    IndexingDupsLocalizedLocalizedClusterTargetLinkLinkAnnotationSourceInfo,
)


class IndexingDupsLocalizedLocalizedClusterTargetLinkLink(UniversalBaseModel):
    """
    Basic information about the link target, i.e. the URL or the language code it's believed to represent.
    """

    annotation_source_info: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingDupsLocalizedLocalizedClusterTargetLinkLinkAnnotationSourceInfo]],
        FieldMetadata(alias="annotationSourceInfo"),
        pydantic.Field(alias="annotationSourceInfo"),
    ] = None
    cross_domain: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="crossDomain"),
        pydantic.Field(
            alias="crossDomain",
            description="For a link A->B where B is represented by this proto, cross_domain := Host(A) != Host(B).",
        ),
    ] = None
    """
    For a link A->B where B is represented by this proto, cross_domain := Host(A) != Host(B).
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL the information in TargetLink refers to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
