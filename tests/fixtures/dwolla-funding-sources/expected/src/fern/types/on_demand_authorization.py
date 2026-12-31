

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .on_demand_authorization_links import OnDemandAuthorizationLinks


class OnDemandAuthorization(UniversalBaseModel):
    links: typing_extensions.Annotated[
        typing.Optional[OnDemandAuthorizationLinks], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None
    body_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bodyText"), pydantic.Field(alias="bodyText")
    ] = None
    button_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="buttonText"), pydantic.Field(alias="buttonText")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
