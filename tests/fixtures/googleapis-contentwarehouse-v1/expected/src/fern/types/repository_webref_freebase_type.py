

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefFreebaseType(UniversalBaseModel):
    """
    The Freebase type information.
    """

    provenance: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Optional - for inferred types the principal source of information.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Optional score. Not present in KG directly but e.g. in WPCat.
    """

    type_fprint: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="typeFprint"),
        pydantic.Field(
            alias="typeFprint",
            description="Fingerprint of type hrid http://cs/google3/repository/webref/universal/base/kg-schema.h;rcl=543911652;l=51",
        ),
    ] = None
    """
    Fingerprint of type hrid http://cs/google3/repository/webref/universal/base/kg-schema.h;rcl=543911652;l=51
    """

    type_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="typeMid"),
        pydantic.Field(
            alias="typeMid",
            description="Mid of this type. Equivalent to type_name, but is more compact. When present, overrides type_name (which can be omitted in this case to save space). This field is deprecated and migrated to fprint.",
        ),
    ] = None
    """
    Mid of this type. Equivalent to type_name, but is more compact. When present, overrides type_name (which can be omitted in this case to save space). This field is deprecated and migrated to fprint.
    """

    type_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="typeName"),
        pydantic.Field(
            alias="typeName",
            description='e.g.: "/business/industry", "/book/book_subject", "/people/person"... HRID of the type. May be missing for optimisation reasons in Refcon, but is present for Qref/Webref. At least one of type_name or type_fprint will be present at all times',
        ),
    ] = None
    """
    e.g.: "/business/industry", "/book/book_subject", "/people/person"... HRID of the type. May be missing for optimisation reasons in Refcon, but is present for Qref/Webref. At least one of type_name or type_fprint will be present at all times
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
