

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityCredentialsZwiebackSessionProto(UniversalBaseModel):
    """
    See go/zwieback. New uses of Zwieback sessions must be approved via go/zwieback-request.
    """

    zwieback_session_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="zwiebackSessionId"), pydantic.Field(alias="zwiebackSessionId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
