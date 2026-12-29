

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .case_mapping_system import CaseMappingSystem


class CaseMapping(UniversalBaseModel):
    external_case_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="externalCaseId"), pydantic.Field(alias="externalCaseId")
    ] = None
    case_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="caseId"), pydantic.Field(alias="caseId")
    ] = None
    municipality_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="municipalityId"), pydantic.Field(alias="municipalityId")
    ] = None
    system: CaseMappingSystem = pydantic.Field()
    """
    System type
    """

    case_type: typing_extensions.Annotated[str, FieldMetadata(alias="caseType"), pydantic.Field(alias="caseType")]
    service_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serviceName"), pydantic.Field(alias="serviceName")
    ] = None
    timestamp: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
