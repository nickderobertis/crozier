

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .json import Json
from .service_type import ServiceType


class Service(UniversalBaseModel):
    """
    A service expressed in the DID document. https://www.w3.org/TR/did-core/#services
    """

    id: str = pydantic.Field()
    """
    The id of the service.
    Requires a URI fragment when use in create / update DID.
    Returns the full ID (with DID prefix) when resolving DID
    """

    type: ServiceType
    service_endpoint: typing_extensions.Annotated[
        Json, FieldMetadata(alias="serviceEndpoint"), pydantic.Field(alias="serviceEndpoint")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
