

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RemoteSubscription(UniversalBaseModel):
    filter_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="filterGroups"), pydantic.Field(alias="filterGroups")
    ] = None
    notes: typing.Optional[str] = None
    callsign: typing.Optional[str] = None
    team: typing.Optional[str] = None
    role: typing.Optional[str] = None
    takv: typing.Optional[str] = None
    uid: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
