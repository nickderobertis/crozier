

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FindDelegatesParameters(UniversalBaseModel):
    """
    FindDelegatesParameters model
    """

    agent_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="agentId"),
        pydantic.Field(alias="agentId", description="Agent contact setting ID"),
    ] = None
    """
    Agent contact setting ID
    """

    principal_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="principalId"),
        pydantic.Field(alias="principalId", description="Principal contact setting ID"),
    ] = None
    """
    Principal contact setting ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
