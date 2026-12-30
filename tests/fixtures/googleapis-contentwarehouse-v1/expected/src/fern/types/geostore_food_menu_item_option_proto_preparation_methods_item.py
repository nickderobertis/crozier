

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreFoodMenuItemOptionProtoPreparationMethodsItem(enum.StrEnum):
    METHOD_UNDEFINED = "METHOD_UNDEFINED"
    BAKED = "BAKED"
    BOILED = "BOILED"
    BLANCHED = "BLANCHED"
    BRAISED = "BRAISED"
    CODDLED = "CODDLED"
    PRESSURE_COOKED = "PRESSURE_COOKED"
    SIMMERED = "SIMMERED"
    STEAMED = "STEAMED"
    STEEPED = "STEEPED"
    GRILLED = "GRILLED"
    FRIED = "FRIED"
    PAN_FRIED = "PAN_FRIED"
    STIR_FRIED = "STIR_FRIED"
    SAUTEED = "SAUTEED"
    ROASTED = "ROASTED"
    BARBECUED = "BARBECUED"
    SEARED = "SEARED"
    SMOKED = "SMOKED"
    FERMENTED = "FERMENTED"
    MARINATED = "MARINATED"
    PICKLED = "PICKLED"
    BASTED = "BASTED"
    KNEADED = "KNEADED"
    OTHER_METHOD = "OTHER_METHOD"

    def visit(
        self,
        method_undefined: typing.Callable[[], T_Result],
        baked: typing.Callable[[], T_Result],
        boiled: typing.Callable[[], T_Result],
        blanched: typing.Callable[[], T_Result],
        braised: typing.Callable[[], T_Result],
        coddled: typing.Callable[[], T_Result],
        pressure_cooked: typing.Callable[[], T_Result],
        simmered: typing.Callable[[], T_Result],
        steamed: typing.Callable[[], T_Result],
        steeped: typing.Callable[[], T_Result],
        grilled: typing.Callable[[], T_Result],
        fried: typing.Callable[[], T_Result],
        pan_fried: typing.Callable[[], T_Result],
        stir_fried: typing.Callable[[], T_Result],
        sauteed: typing.Callable[[], T_Result],
        roasted: typing.Callable[[], T_Result],
        barbecued: typing.Callable[[], T_Result],
        seared: typing.Callable[[], T_Result],
        smoked: typing.Callable[[], T_Result],
        fermented: typing.Callable[[], T_Result],
        marinated: typing.Callable[[], T_Result],
        pickled: typing.Callable[[], T_Result],
        basted: typing.Callable[[], T_Result],
        kneaded: typing.Callable[[], T_Result],
        other_method: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.METHOD_UNDEFINED:
            return method_undefined()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.BAKED:
            return baked()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.BOILED:
            return boiled()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.BLANCHED:
            return blanched()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.BRAISED:
            return braised()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.CODDLED:
            return coddled()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.PRESSURE_COOKED:
            return pressure_cooked()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.SIMMERED:
            return simmered()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.STEAMED:
            return steamed()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.STEEPED:
            return steeped()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.GRILLED:
            return grilled()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.FRIED:
            return fried()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.PAN_FRIED:
            return pan_fried()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.STIR_FRIED:
            return stir_fried()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.SAUTEED:
            return sauteed()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.ROASTED:
            return roasted()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.BARBECUED:
            return barbecued()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.SEARED:
            return seared()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.SMOKED:
            return smoked()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.FERMENTED:
            return fermented()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.MARINATED:
            return marinated()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.PICKLED:
            return pickled()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.BASTED:
            return basted()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.KNEADED:
            return kneaded()
        if self is GeostoreFoodMenuItemOptionProtoPreparationMethodsItem.OTHER_METHOD:
            return other_method()
