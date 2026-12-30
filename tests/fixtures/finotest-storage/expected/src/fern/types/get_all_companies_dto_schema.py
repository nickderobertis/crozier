

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .company_state import CompanyState


class GetAllCompaniesDtoSchema(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    legal_identifier: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="legalIdentifier"), pydantic.Field(alias="legalIdentifier")
    ] = None
    hostname: typing.Optional[str] = None
    commercial_segment_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="commercialSegmentName"),
        pydantic.Field(alias="commercialSegmentName"),
    ] = None
    state: typing.Optional[CompanyState] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
