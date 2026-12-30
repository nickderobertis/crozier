

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_dups_localized_localized_cluster_target_link_link import (
    IndexingDupsLocalizedLocalizedClusterTargetLinkLink,
)
from .indexing_dups_localized_localized_cluster_target_link_metadata import (
    IndexingDupsLocalizedLocalizedClusterTargetLinkMetadata,
)
from .indexing_dups_localized_localized_cluster_target_link_target_doc_data import (
    IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocData,
)
from .indexing_dups_localized_localized_cluster_target_link_validation_status import (
    IndexingDupsLocalizedLocalizedClusterTargetLinkValidationStatus,
)


class IndexingDupsLocalizedLocalizedClusterTargetLink(UniversalBaseModel):
    """
    Message containing information about the localized URL linked to from this document in a localized-variation-context.
    """

    link_data: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterTargetLinkLink],
        FieldMetadata(alias="linkData"),
        pydantic.Field(alias="linkData"),
    ] = None
    meta_data: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterTargetLinkMetadata],
        FieldMetadata(alias="metaData"),
        pydantic.Field(alias="metaData"),
    ] = None
    target_doc_data: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterTargetLinkTargetDocData],
        FieldMetadata(alias="targetDocData"),
        pydantic.Field(alias="targetDocData"),
    ] = None
    validation_status: typing_extensions.Annotated[
        typing.Optional[IndexingDupsLocalizedLocalizedClusterTargetLinkValidationStatus],
        FieldMetadata(alias="validationStatus"),
        pydantic.Field(alias="validationStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
