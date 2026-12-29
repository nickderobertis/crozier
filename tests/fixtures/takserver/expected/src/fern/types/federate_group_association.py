

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .federate_group_association_direction import FederateGroupAssociationDirection


class FederateGroupAssociation(UniversalBaseModel):
    group: typing.Optional[str] = None
    direction: typing.Optional[FederateGroupAssociationDirection] = None
    federate_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="federateId"), pydantic.Field(alias="federateId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
