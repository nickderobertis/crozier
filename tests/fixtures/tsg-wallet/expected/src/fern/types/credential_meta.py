

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CredentialMeta(UniversalBaseModel):
    vct_values: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    For SD-JWT VC: allowed vct values
    """

    type_values: typing.Optional[typing.List[typing.List[str]]] = pydantic.Field(default=None)
    """
    For W3C VC: allowed type values
    """

    doctype_value: typing.Optional[str] = pydantic.Field(default=None)
    """
    For mdoc: document type value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
