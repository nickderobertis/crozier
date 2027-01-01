

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TravelRuleValidateTransactionResponse(UniversalBaseModel):
    is_valid: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isValid"),
        pydantic.Field(
            alias="isValid",
            description='"isValid" will tell you if you have collected all the information needed for the travel rule data transfer. Once this field = "true", you can move on to the next step which is to transfer the front-end information to your back-end and perform Travel Rule Transaction create',
        ),
    ]
    """
    "isValid" will tell you if you have collected all the information needed for the travel rule data transfer. Once this field = "true", you can move on to the next step which is to transfer the front-end information to your back-end and perform Travel Rule Transaction create
    """

    type: str = pydantic.Field()
    """
    "type" will tell you if the virtual asset value converted to FIAT value of the withdrawal request is above (=TRAVELRULE) or below (=BELOW_THRESHOLD) the threshold in your jurisdiction. If it is to an unhosted wallet which does not require travel rule information to be sent and only collected, it will say NON_CUSTODIAL.
    """

    beneficiary_address_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="beneficiaryAddressType"),
        pydantic.Field(
            alias="beneficiaryAddressType",
            description='"beneficiaryAddressType" will tell you if your blockchain analytics provider or internal address book has been able to identify the wallet address.',
        ),
    ]
    """
    "beneficiaryAddressType" will tell you if your blockchain analytics provider or internal address book has been able to identify the wallet address.
    """

    address_source: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="addressSource"),
        pydantic.Field(
            alias="addressSource",
            description='"addressSource" will tell you if the address was found in your internal address book or identified by the blockchain analytics provider.',
        ),
    ]
    """
    "addressSource" will tell you if the address was found in your internal address book or identified by the blockchain analytics provider.
    """

    beneficiary_vas_pdid: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="beneficiaryVASPdid"),
        pydantic.Field(alias="beneficiaryVASPdid", description="The VASP DID of the beneficiary VASP"),
    ]
    """
    The VASP DID of the beneficiary VASP
    """

    beneficiary_vas_pname: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="beneficiaryVASPname"),
        pydantic.Field(
            alias="beneficiaryVASPname",
            description='"beneficiaryVASPname" will tell you the name of the VASP that has been identified as the owner of the wallet address. This name is used in a subsequent call to get its DID.',
        ),
    ]
    """
    "beneficiaryVASPname" will tell you the name of the VASP that has been identified as the owner of the wallet address. This name is used in a subsequent call to get its DID.
    """

    warnings: typing.List[str] = pydantic.Field()
    """
    "errors/warnings" will tell you what information about the beneficiary you need to collect from the sender.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
