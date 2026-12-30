

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_link_kind_flags_cluster import RepositoryWebrefLinkKindFlagsCluster
from .repository_webref_link_kind_flags_geo_containment import RepositoryWebrefLinkKindFlagsGeoContainment
from .repository_webref_link_kind_flags_implication import RepositoryWebrefLinkKindFlagsImplication
from .repository_webref_link_kind_flags_latent_entity import RepositoryWebrefLinkKindFlagsLatentEntity
from .repository_webref_link_kind_flags_mdvc import RepositoryWebrefLinkKindFlagsMdvc
from .repository_webref_link_kind_flags_property import RepositoryWebrefLinkKindFlagsProperty


class RepositoryWebrefLinkKindFlags(UniversalBaseModel):
    """
    A bitmap of bool values associated with a link kind. Next available tag: 12
    """

    cluster: typing.Optional[RepositoryWebrefLinkKindFlagsCluster] = None
    geo_containment: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefLinkKindFlagsGeoContainment],
        FieldMetadata(alias="geoContainment"),
        pydantic.Field(alias="geoContainment"),
    ] = None
    implication: typing.Optional[RepositoryWebrefLinkKindFlagsImplication] = None
    latent_entity: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefLinkKindFlagsLatentEntity],
        FieldMetadata(alias="latentEntity"),
        pydantic.Field(alias="latentEntity"),
    ] = None
    mdvc: typing.Optional[RepositoryWebrefLinkKindFlagsMdvc] = None
    property: typing.Optional[RepositoryWebrefLinkKindFlagsProperty] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
