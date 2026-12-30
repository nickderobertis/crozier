

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .case_status_dto_system import CaseStatusDtoSystem


class CaseStatusDto(UniversalBaseModel):
    """
    Case status model
    """

    system: typing.Optional[CaseStatusDtoSystem] = pydantic.Field(default=None)
    """
    The system type
    """

    case_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="caseType"),
        pydantic.Field(alias="caseType", description="The case type"),
    ] = None
    """
    The case type
    """

    external_case_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="externalCaseId"),
        pydantic.Field(alias="externalCaseId", description="The external case id"),
    ] = None
    """
    The external case id
    """

    case_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="caseId"), pydantic.Field(alias="caseId", description="The case id")
    ] = None
    """
    The case id
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Case status
    """

    service_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serviceName"),
        pydantic.Field(alias="serviceName", description="Service name"),
    ] = None
    """
    Service name
    """

    timestamp: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The timestamp
    """

    namespace: typing.Optional[str] = pydantic.Field(default=None)
    """
    The namespace
    """

    errand_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="errandNumber"),
        pydantic.Field(alias="errandNumber", description="The errand number"),
    ] = None
    """
    The errand number
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
