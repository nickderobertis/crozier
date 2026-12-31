

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.endorsement_dto import EndorsementDto


class OrganizationsFetchEndorsementsResponse(UniversalBaseModel):
    data: typing.List[EndorsementDto]
    count: typing.Optional[int] = None
    page: typing.Optional[int] = None
    per_page: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="perPage"), pydantic.Field(alias="perPage")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
