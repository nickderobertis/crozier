

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .local_www_info_address import LocalWwwInfoAddress
from .local_www_info_cluster import LocalWwwInfoCluster
from .local_www_info_opening_hours import LocalWwwInfoOpeningHours
from .local_www_info_phone import LocalWwwInfoPhone
from .local_www_info_wrapptor_item import LocalWwwInfoWrapptorItem
from .repository_annotations_geo_topicality import RepositoryAnnotationsGeoTopicality


class LocalWwwInfo(UniversalBaseModel):
    """
    Next Id: 36
    """

    address: typing.Optional[typing.List[LocalWwwInfoAddress]] = None
    brick_and_mortar_strength: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="brickAndMortarStrength"),
        pydantic.Field(alias="brickAndMortarStrength"),
    ] = None
    cluster: typing.Optional[typing.List[LocalWwwInfoCluster]] = None
    docid: typing.Optional[str] = None
    geotopicality: typing.Optional[RepositoryAnnotationsGeoTopicality] = pydantic.Field(default=None)
    """
    Information about geo locations, rather than individual businesses.
    """

    hours: typing.Optional[typing.List[LocalWwwInfoOpeningHours]] = None
    is_large_chain: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isLargeChain"),
        pydantic.Field(
            alias="isLargeChain", description="Does this LocalWWWInfo represent a widely-distributed chain?"
        ),
    ] = None
    """
    Does this LocalWWWInfo represent a widely-distributed chain?
    """

    is_large_localwwwinfo: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isLargeLocalwwwinfo"), pydantic.Field(alias="isLargeLocalwwwinfo")
    ] = None
    phone: typing.Optional[typing.List[LocalWwwInfoPhone]] = None
    site_siblings: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="siteSiblings"),
        pydantic.Field(
            alias="siteSiblings", description="These are per-document signals independent of any particular address."
        ),
    ] = None
    """
    These are per-document signals independent of any particular address.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    These are for convenience during intermediate data processing, and should be cleared before the data gets into doc-joins.
    """

    wrapptor_item: typing_extensions.Annotated[
        typing.Optional[typing.List[LocalWwwInfoWrapptorItem]],
        FieldMetadata(alias="wrapptorItem"),
        pydantic.Field(alias="wrapptorItem"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(LocalWwwInfo)
