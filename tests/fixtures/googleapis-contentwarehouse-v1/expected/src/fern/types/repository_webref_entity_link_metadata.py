

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_link_kind_flags import RepositoryWebrefLinkKindFlags
from .repository_webref_link_kind_info import RepositoryWebrefLinkKindInfo


class RepositoryWebrefEntityLinkMetadata(UniversalBaseModel):
    """
    Metadata about the nature of the link.
    """

    aggregate_flags: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefLinkKindFlags],
        FieldMetadata(alias="aggregateFlags"),
        pydantic.Field(alias="aggregateFlags", description="The aggregate kind flags for the link."),
    ] = None
    """
    The aggregate kind flags for the link.
    """

    kind_info: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefLinkKindInfo]],
        FieldMetadata(alias="kindInfo"),
        pydantic.Field(alias="kindInfo", description="Information about all the link kinds associated with the link."),
    ] = None
    """
    Information about all the link kinds associated with the link.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
