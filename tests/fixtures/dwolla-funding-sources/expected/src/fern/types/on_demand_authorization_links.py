

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .on_demand_authorization_links_self import OnDemandAuthorizationLinksSelf


class OnDemandAuthorizationLinks(UniversalBaseModel):
    self_: typing_extensions.Annotated[
        typing.Optional[OnDemandAuthorizationLinksSelf], FieldMetadata(alias="self"), pydantic.Field(alias="self")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
