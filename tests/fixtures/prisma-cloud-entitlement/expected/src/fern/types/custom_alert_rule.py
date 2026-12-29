

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CustomAlertRule(UniversalBaseModel):
    """
    Singly associated alert rules which cannot exist in the system without the account group
    """

    alert_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="alertId"), pydantic.Field(alias="alertId")
    ] = None
    alert_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="alertName"), pydantic.Field(alias="alertName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
