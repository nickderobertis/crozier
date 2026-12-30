

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreVehicleAttributeFilterProtoHazardousGoodsItem(enum.StrEnum):
    HAZARDOUS_GOODS_TYPE_UNSPECIFIED = "HAZARDOUS_GOODS_TYPE_UNSPECIFIED"
    EXPLOSIVES = "EXPLOSIVES"
    GASES = "GASES"
    FLAMMABLE = "FLAMMABLE"
    COMBUSTIBLE = "COMBUSTIBLE"
    ORGANIC = "ORGANIC"
    POISON = "POISON"
    RADIOACTIVE = "RADIOACTIVE"
    CORROSIVE = "CORROSIVE"
    ASPIRATION_HAZARD = "ASPIRATION_HAZARD"
    ENVIRONMENTAL_HAZARD = "ENVIRONMENTAL_HAZARD"
    OTHER = "OTHER"

    def visit(
        self,
        hazardous_goods_type_unspecified: typing.Callable[[], T_Result],
        explosives: typing.Callable[[], T_Result],
        gases: typing.Callable[[], T_Result],
        flammable: typing.Callable[[], T_Result],
        combustible: typing.Callable[[], T_Result],
        organic: typing.Callable[[], T_Result],
        poison: typing.Callable[[], T_Result],
        radioactive: typing.Callable[[], T_Result],
        corrosive: typing.Callable[[], T_Result],
        aspiration_hazard: typing.Callable[[], T_Result],
        environmental_hazard: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.HAZARDOUS_GOODS_TYPE_UNSPECIFIED:
            return hazardous_goods_type_unspecified()
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.EXPLOSIVES:
            return explosives()
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.GASES:
            return gases()
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.FLAMMABLE:
            return flammable()
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.COMBUSTIBLE:
            return combustible()
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.ORGANIC:
            return organic()
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.POISON:
            return poison()
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.RADIOACTIVE:
            return radioactive()
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.CORROSIVE:
            return corrosive()
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.ASPIRATION_HAZARD:
            return aspiration_hazard()
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.ENVIRONMENTAL_HAZARD:
            return environmental_hazard()
        if self is GeostoreVehicleAttributeFilterProtoHazardousGoodsItem.OTHER:
            return other()
