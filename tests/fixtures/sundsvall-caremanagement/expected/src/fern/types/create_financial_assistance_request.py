

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .financial_assistance_data import FinancialAssistanceData


class CreateFinancialAssistanceRequest(UniversalBaseModel):
    """
    Request to create a financial assistance errand.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of the errand
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the errand
    """

    priority: typing.Optional[str] = pydantic.Field(default=None)
    """
    Priority of the errand
    """

    reporter_user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="reporterUserId"),
        pydantic.Field(alias="reporterUserId", description="Id of the reporting user"),
    ] = None
    """
    Id of the reporting user
    """

    assigned_user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="assignedUserId"),
        pydantic.Field(alias="assignedUserId", description="Id of the assigned user"),
    ] = None
    """
    Id of the assigned user
    """

    data: typing.Optional[FinancialAssistanceData] = pydantic.Field(default=None)
    """
    The typed financial assistance application payload
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
