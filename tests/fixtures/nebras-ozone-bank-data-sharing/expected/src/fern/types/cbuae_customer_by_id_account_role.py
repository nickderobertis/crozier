

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeCustomerByIdAccountRole(enum.StrEnum):
    """
    Specifies the Party's role with respect to the related account. Allowed values
    are defined based on ISO 20022 definitions as follows:

      - Administrator: The party that administers the account and is not the
        account owner.
      - Beneficiary: Ultimate party that is entitled to receive the benefits
        of the ownership of the account.
      - CustodianForMinor: Entity that holds the account on behalf of a legal
        minor. Although the account is registered under the name of the minor,
        the custodian retains control of the account.
      - Granter: Granter role in the hedge funds industry.
      - LegalGuardian: Party that has been appointed by a legal authority to act on
        behalf of a person judged to be incapacitated.
      - OtherParty: An other type of party. Used when a given account role cannot
        be mapped to the role defined at the LFI.
      - PowerOfAttorney: Power of attorney which is held by the party.
      - Principal: Party acts as principal for the account for trading purposes.
      - Protector: Person appointed under a trust instrument to direct or
        restrain the trustees in relation to their administration of an account
        held in trust.
      - RegisteredShareholderName: Party for which shares are to be registered,
        for share holding accounts only.
      - SecondaryOwner: Entity that is not the primary owner when the ownership of
        an account is split among several owners.
      - SeniorManagingOfficial: Party that makes, or participates in the making of,
        decisions that affect the whole, or a substantial part, of the business of
        a customer of a reporting entity or that has the capacity to affect
        significantly the financial standing of a customer of a reporting entity.
      - Settlor: Entity that creates a trust or contributes assets to the trust.
      - SuccessorOnDeath: Deceased's estate, or successor, to whom account
        ownership will be transferred upon the death of one of the
        owners.
    """

    ADMINISTRATOR = "Administrator"
    BENEFICIARY = "Beneficiary"
    CUSTODIAN_FOR_MINOR = "CustodianForMinor"
    GRANTER = "Granter"
    LEGAL_GUARDIAN = "LegalGuardian"
    OTHER_PARTY = "OtherParty"
    POWER_OF_ATTORNEY = "PowerOfAttorney"
    PRINCIPAL = "Principal"
    PROTECTOR = "Protector"
    REGISTERED_SHAREHOLDER_NAME = "RegisteredShareholderName"
    SECONDARY_OWNER = "SecondaryOwner"
    SENIOR_MANAGING_OFFICIAL = "SeniorManagingOfficial"
    SETTLOR = "Settlor"
    SUCCESSOR_ON_DEATH = "SuccessorOnDeath"

    def visit(
        self,
        administrator: typing.Callable[[], T_Result],
        beneficiary: typing.Callable[[], T_Result],
        custodian_for_minor: typing.Callable[[], T_Result],
        granter: typing.Callable[[], T_Result],
        legal_guardian: typing.Callable[[], T_Result],
        other_party: typing.Callable[[], T_Result],
        power_of_attorney: typing.Callable[[], T_Result],
        principal: typing.Callable[[], T_Result],
        protector: typing.Callable[[], T_Result],
        registered_shareholder_name: typing.Callable[[], T_Result],
        secondary_owner: typing.Callable[[], T_Result],
        senior_managing_official: typing.Callable[[], T_Result],
        settlor: typing.Callable[[], T_Result],
        successor_on_death: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CbuaeCustomerByIdAccountRole.ADMINISTRATOR:
            return administrator()
        if self is CbuaeCustomerByIdAccountRole.BENEFICIARY:
            return beneficiary()
        if self is CbuaeCustomerByIdAccountRole.CUSTODIAN_FOR_MINOR:
            return custodian_for_minor()
        if self is CbuaeCustomerByIdAccountRole.GRANTER:
            return granter()
        if self is CbuaeCustomerByIdAccountRole.LEGAL_GUARDIAN:
            return legal_guardian()
        if self is CbuaeCustomerByIdAccountRole.OTHER_PARTY:
            return other_party()
        if self is CbuaeCustomerByIdAccountRole.POWER_OF_ATTORNEY:
            return power_of_attorney()
        if self is CbuaeCustomerByIdAccountRole.PRINCIPAL:
            return principal()
        if self is CbuaeCustomerByIdAccountRole.PROTECTOR:
            return protector()
        if self is CbuaeCustomerByIdAccountRole.REGISTERED_SHAREHOLDER_NAME:
            return registered_shareholder_name()
        if self is CbuaeCustomerByIdAccountRole.SECONDARY_OWNER:
            return secondary_owner()
        if self is CbuaeCustomerByIdAccountRole.SENIOR_MANAGING_OFFICIAL:
            return senior_managing_official()
        if self is CbuaeCustomerByIdAccountRole.SETTLOR:
            return settlor()
        if self is CbuaeCustomerByIdAccountRole.SUCCESSOR_ON_DEATH:
            return successor_on_death()
