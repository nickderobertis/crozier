

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .trawler_client_service_info_client_labels import TrawlerClientServiceInfoClientLabels


class TrawlerClientServiceInfo(UniversalBaseModel):
    """
    ClientServiceInfo is meant for trawler/harpoon clients which are in turn services to store some data specific to their clients. E.g., Kodachrome may serve multiple other clients. In this case they can store their client name here. Webmirror may also store the feed name here even though a feed is technically not a service client. ClientServiceInfo is in nature similar to ClientInfo, except it's stored in FetchReplyData (i.e., trawler logs), whereas ClientInfo is copied to FetchReply (outside FetchReplyData), thus it's not stored in trawler logs.
    """

    delegated_project_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DelegatedProjectName"),
        pydantic.Field(
            alias="DelegatedProjectName",
            description="Project delegation name to support bandwidth enforcement. Harpoon will call SetDelegatedUser() with the specified DelegatedProjectName and a domain associated with the RequestorID provided in the client capatibility file.",
        ),
    ] = None
    """
    Project delegation name to support bandwidth enforcement. Harpoon will call SetDelegatedUser() with the specified DelegatedProjectName and a domain associated with the RequestorID provided in the client capatibility file.
    """

    service_client_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ServiceClientID"), pydantic.Field(alias="ServiceClientID")
    ] = None
    client_labels: typing_extensions.Annotated[
        typing.Optional[typing.List[TrawlerClientServiceInfoClientLabels]],
        FieldMetadata(alias="clientLabels"),
        pydantic.Field(alias="clientLabels"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
