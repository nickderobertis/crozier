

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .client_compliance_data import ClientComplianceData
from .system_compliance_data import SystemComplianceData


class ComplianceData(UniversalBaseModel):
    system_compliance: typing_extensions.Annotated[
        typing.Optional[SystemComplianceData],
        FieldMetadata(alias="systemCompliance"),
        pydantic.Field(alias="systemCompliance", description="System-level compliance settings"),
    ] = None
    """
    System-level compliance settings
    """

    client_compliance: typing_extensions.Annotated[
        typing.Optional[typing.List[ClientComplianceData]],
        FieldMetadata(alias="clientCompliance"),
        pydantic.Field(alias="clientCompliance", description="Client-level compliance data"),
    ] = None
    """
    Client-level compliance data
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
