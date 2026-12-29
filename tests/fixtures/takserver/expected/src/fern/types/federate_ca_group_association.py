

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .federate_ca_group_association_direction import FederateCaGroupAssociationDirection


class FederateCaGroupAssociation(UniversalBaseModel):
    ca_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="caId"), pydantic.Field(alias="caId")
    ] = None
    group: typing.Optional[str] = None
    direction: typing.Optional[FederateCaGroupAssociationDirection] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
