

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_dups_localized_localized_cluster_target_link import IndexingDupsLocalizedLocalizedClusterTargetLink


class IndexingDupsLocalizedLocalizedClusterTargetLinkSets(UniversalBaseModel):
    direct_target_link: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingDupsLocalizedLocalizedClusterTargetLink]],
        FieldMetadata(alias="directTargetLink"),
        pydantic.Field(
            alias="directTargetLink", description="Direct links are the simplest scenarios where A simply links to B."
        ),
    ] = None
    """
    Direct links are the simplest scenarios where A simply links to B.
    """

    indirect_target_link: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingDupsLocalizedLocalizedClusterTargetLink]],
        FieldMetadata(alias="indirectTargetLink"),
        pydantic.Field(
            alias="indirectTargetLink",
            description="Repeated field for URLs that are not directly linking to the document TargetLink refers to. We can encounter the following scenario: A -> Links to B -> links to C (i.e. without (A) linking to (C)). In the context of B, indirect_inclusion would include the link to 'C' but not the link back to 'A'.",
        ),
    ] = None
    """
    Repeated field for URLs that are not directly linking to the document TargetLink refers to. We can encounter the following scenario: A -> Links to B -> links to C (i.e. without (A) linking to (C)). In the context of B, indirect_inclusion would include the link to 'C' but not the link back to 'A'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
