

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .mission import Mission


class FederateMissionPerConnectionSettings(UniversalBaseModel):
    mission_federate_default: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="missionFederateDefault"),
        pydantic.Field(alias="missionFederateDefault"),
    ] = None
    missions: typing.Optional[typing.List[Mission]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(FederateMissionPerConnectionSettings)
