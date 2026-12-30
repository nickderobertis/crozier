

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PersonalizationSettingsApiProtoLocalDiscoveryOpaRecipesContext(UniversalBaseModel):
    """
    LINT.IfChange Contexts regarding the preferences from OPA_RECIPES. For example, users can click a recipes and say they don't like one cuisine. OpaRecipesContext will contain the doc_id/url of that recipes.
    """

    doc_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="docId"),
        pydantic.Field(alias="docId", description="The recipe doc id where the setting comes from."),
    ] = None
    """
    The recipe doc id where the setting comes from.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The recipe url where the setting comes from.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
