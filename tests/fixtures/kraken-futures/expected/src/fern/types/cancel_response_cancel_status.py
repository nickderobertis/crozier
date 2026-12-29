

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CancelResponseCancelStatus(UniversalBaseModel):
    cli_ord_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cliOrdId"),
        pydantic.Field(alias="cliOrdId", description="The client order ID. Shown only if the client specified one."),
    ] = None
    """
    The client order ID. Shown only if the client specified one.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
