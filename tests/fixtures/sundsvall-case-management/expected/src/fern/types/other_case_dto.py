

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .attachment_dto import AttachmentDto
from .facility_dto import FacilityDto
from .other_case_dto_stakeholders_item import OtherCaseDtoStakeholdersItem


class OtherCaseDto(UniversalBaseModel):
    """
    Other case model
    """

    external_case_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="externalCaseId"),
        pydantic.Field(alias="externalCaseId", description="Case ID from the client."),
    ]
    """
    Case ID from the client.
    """

    case_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="caseType"), pydantic.Field(alias="caseType", description="The case type")
    ]
    """
    The case type
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Some description of the case.
    """

    case_title_addition: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="caseTitleAddition"),
        pydantic.Field(
            alias="caseTitleAddition",
            description="Additions to the case title. Right now only applicable to cases of CaseType: NYBYGGNAD_ANSOKAN_OM_BYGGLOV.",
        ),
    ] = None
    """
    Additions to the case title. Right now only applicable to cases of CaseType: NYBYGGNAD_ANSOKAN_OM_BYGGLOV.
    """

    stakeholders: typing.List[OtherCaseDtoStakeholdersItem] = pydantic.Field()
    """
    The stakeholders in the case
    """

    attachments: typing.Optional[typing.List[AttachmentDto]] = pydantic.Field(default=None)
    """
    The attachments in the case
    """

    extra_parameters: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="extraParameters"),
        pydantic.Field(alias="extraParameters", description="Extra parameters for the case."),
    ] = None
    """
    Extra parameters for the case.
    """

    facilities: typing.List[FacilityDto] = pydantic.Field()
    """
    The facilities in the case
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
