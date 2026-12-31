

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ambassador_application_response_data_ambassador_status import AmbassadorApplicationResponseDataAmbassadorStatus


class AmbassadorApplicationResponseData(UniversalBaseModel):
    success: typing.Optional[bool] = None
    ambassador_status: typing_extensions.Annotated[
        typing.Optional[AmbassadorApplicationResponseDataAmbassadorStatus],
        FieldMetadata(alias="ambassadorStatus"),
        pydantic.Field(alias="ambassadorStatus"),
    ] = None
    college_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="collegeName"), pydantic.Field(alias="collegeName")
    ] = None
    graduation_year: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="graduationYear"), pydantic.Field(alias="graduationYear")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
