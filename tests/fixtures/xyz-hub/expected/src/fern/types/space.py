

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cache_profile import CacheProfile
from .connector import Connector
from .copyright import Copyright
from .extension import Extension
from .searchable_properties import SearchableProperties
from .space_client_info import SpaceClientInfo
from .space_license import SpaceLicense
from .space_storage import SpaceStorage


class Space(UniversalBaseModel):
    """
    A data holder for features which points to a persistent storage.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The unique identifier of the space which consists of an (optional) prefix and a base part (prefix-base).
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The space title.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    The space description in markdown format.
    """

    owner: typing.Optional[str] = pydantic.Field(default=None)
    """
    The identifier of the owner of this space, most likely the HERE account ID.
    """

    shared: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If set to __true__, every authenticated user can read the features in the space.
    When publishing a space it's also recommended to set the fields __copyright__ & __license__.
    """

    read_only: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="readOnly"),
        pydantic.Field(
            alias="readOnly",
            description="A flag indicating whether the space allows write operations (false) or not (true).",
        ),
    ] = None
    """
    A flag indicating whether the space allows write operations (false) or not (true).
    """

    copyright: typing.Optional[typing.List[Copyright]] = None
    license: typing.Optional[SpaceLicense] = pydantic.Field(default=None)
    """
    Information about the license bound to the data within the space.
    """

    storage: typing.Optional[SpaceStorage] = None
    extends: typing.Optional[Extension] = None
    client: typing.Optional[SpaceClientInfo] = None
    packages: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of packages that this space belongs to.
    """

    cid: typing.Optional[str] = pydantic.Field(default=None)
    """
    An additional identifier specifying a context of the owner.
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(
            alias="createdAt",
            description="The UNIX Epoch time of when this space has been created (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.",
        ),
    ] = None
    """
    The UNIX Epoch time of when this space has been created (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(
            alias="updatedAt",
            description="The UNIX Epoch time of when this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.",
        ),
    ] = None
    """
    The UNIX Epoch time of when this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.
    """

    cache_ttl: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="cacheTTL"),
        pydantic.Field(
            alias="cacheTTL",
            description="The maximum amount of seconds of how long to hold objects of this Space in a cache.",
        ),
    ] = None
    """
    The maximum amount of seconds of how long to hold objects of this Space in a cache.
    """

    content_updated_at: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contentUpdatedAt"),
        pydantic.Field(
            alias="contentUpdatedAt",
            description="The UNIX Epoch time of when the content of this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.",
        ),
    ] = None
    """
    The UNIX Epoch time of when the content of this space has been last updated (in milliseconds since 01.01.1970). Defaults to October 1st, 2018.
    """

    searchable_properties: typing_extensions.Annotated[
        typing.Optional[SearchableProperties],
        FieldMetadata(alias="searchableProperties"),
        pydantic.Field(alias="searchableProperties"),
    ] = None
    volatility_at_last_content_update: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="volatilityAtLastContentUpdate"),
        pydantic.Field(
            alias="volatilityAtLastContentUpdate",
            description="The calculated volatility at the last content update time.",
        ),
    ] = None
    """
    The calculated volatility at the last content update time.
    """

    volatility: typing.Optional[float] = pydantic.Field(default=None)
    """
    An indicator, if the data in the space is edited often ( value tends to 1 ) or static ( value tends to 0 ).
    """

    rights: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The list of rights the current user has when accessing the space. This property is only shown when listing spaces with the option _includeRights=true_
    """

    auto_cache_profile: typing_extensions.Annotated[
        typing.Optional[CacheProfile], FieldMetadata(alias="autoCacheProfile"), pydantic.Field(alias="autoCacheProfile")
    ] = None
    listeners: typing.Optional[typing.List[Connector]] = pydantic.Field(default=None)
    """
    A list of connector configurations in which Data Hub sends events asynchronously.
    """

    processors: typing.Optional[typing.List[Connector]] = pydantic.Field(default=None)
    """
    A list of connector configurations in which Data Hub sends events synchronously.
    """

    versions_to_keep: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="versionsToKeep"),
        pydantic.Field(
            alias="versionsToKeep",
            description='Defines how many versions will be kept, while older versions may be purged. By default this value will be set to 1. That means there will be only one (HEAD) state of the space and no further versions will be kept. If the value is bigger than 1, then older versions, up to the "versionsToKeep" version, can be retrieved by e.g. ?version=<version_number>',
        ),
    ] = None
    """
    Defines how many versions will be kept, while older versions may be purged. By default this value will be set to 1. That means there will be only one (HEAD) state of the space and no further versions will be kept. If the value is bigger than 1, then older versions, up to the "versionsToKeep" version, can be retrieved by e.g. ?version=<version_number>
    """

    tags: typing.Optional[typing.Dict[str, int]] = pydantic.Field(default=None)
    """
    A map containing the tag ids and the respective referenced versions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
