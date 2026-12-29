

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .endpoint_capability import EndpointCapability
from .endpoint_type import EndpointType


class Endpoint(UniversalBaseModel):
    id: str
    external_id: str
    application_id: str
    software_version_id: str
    endpoint_type: EndpointType
    tenant_id: str = pydantic.Field()
    """
    The tenant ID of the endpoint
    """

    capabilities: typing.List[EndpointCapability]
    allow_delete_by_user: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Flag indicating whether the user is allowed to delete this endpoint.
    """

    connections_uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    URI pointing to where the user can manage the entity connected to this endpoint, e.g. to disconnect or delete equipment from an equipment vendor.
    """

    owner_endpoint_external_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    External ID of the endpoint that owns (is the parent of) this endpoint, if any.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
