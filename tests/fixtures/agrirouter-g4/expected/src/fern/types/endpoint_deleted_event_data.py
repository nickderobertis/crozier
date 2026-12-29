

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EndpointDeletedEventData(UniversalBaseModel):
    """
    Data structure for ENDPOINT_DELETED events. This event would arrive whenever one of the endpoints of the application is deleted from agrirouter, either by this API or by other means.
    """

    id: str = pydantic.Field()
    """
    The agrirouter endpoint ID of the deleted endpoint.
    """

    external_id: str = pydantic.Field()
    """
    The external ID of the deleted endpoint, which was provided when creating or updating the endpoint.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
