

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancingsWarrantiesWarrantySubType(enum.StrEnum):
    """
    Denominação/Identificação do sub tipo da garantia que avaliza a Modalidade da Operação de Crédito contratada (Doc 3040, Anexo 12).
    """

    ACOES_DEBENTURES = "ACOES_DEBENTURES"
    APLICACOES_FINANCEIRAS_RENDA_FIXA = "APLICACOES_FINANCEIRAS_RENDA_FIXA"
    APLICACOES_FINANCEIRAS_RENDA_VARIAVEL = "APLICACOES_FINANCEIRAS_RENDA_VARIAVEL"
    APOLICES_CREDITO_EXPORTACAO = "APOLICES_CREDITO_EXPORTACAO"
    CCR_CONVENIO_CREDITOS_RECIPROCOS = "CCR_CONVENIO_CREDITOS_RECIPROCOS"
    CHEQUES = "CHEQUES"
    CIVIL = "CIVIL"
    DIREITOS_SOBRE_ALUGUEIS = "DIREITOS_SOBRE_ALUGUEIS"
    DEPOSITOS_A_VISTA_A_PRAZO_POUPANCA_OURO_TITULOS_PUBLICOS_FEDERAIS_ART36 = (
        "DEPOSITOS_A_VISTA_A_PRAZO_POUPANCA_OURO_TITULOS_PUBLICOS_FEDERAIS_ART_36"
    )
    DEPOSITO_TITULOS_EMITIDOS_ENTIDADES_ART23 = "DEPOSITO_TITULOS_EMITIDOS_ENTIDADES_ART_23"
    DUPLICATAS = "DUPLICATAS"
    EMD_ENTIDADES_MULTILATERAIS_DESENVOLVIMENTO_ART37 = "EMD_ENTIDADES_MULTILATERAIS_DESENVOLVIMENTO_ART_37"
    EQUIPAMENTOS = "EQUIPAMENTOS"
    ESTADUAL_OU_DISTRITAL = "ESTADUAL_OU_DISTRITAL"
    FATURA_CARTAO_CREDITO = "FATURA_CARTAO_CREDITO"
    FEDERAL = "FEDERAL"
    FCVS_FUNDO_COMPENSACAO_VARIACOES_SALARIAIS = "FCVS_FUNDO_COMPENSACAO_VARIACOES_SALARIAIS"
    FGI_FUNDO_GARANTIDOR_INVESTIMENTOS = "FGI_FUNDO_GARANTIDOR_INVESTIMENTOS"
    FGPC_FUNDO_GARANTIA_PROMOCAO_COMPETIT = "FGPC_FUNDO_GARANTIA_PROMOCAO_COMPETIT"
    FGTS_FUNDO_GARANTIA_TEMPO_SERVICO = "FGTS_FUNDO_GARANTIA_TEMPO_SERVICO"
    FUNDO_GARANTIDOR_AVAL = "FUNDO_GARANTIDOR_AVAL"
    GARANTIA_PRESTADA_FGPC_LEI9531ART37 = "GARANTIA_PRESTADA_FGPC_LEI_9531_ART_37"
    GARANTIA_PRESTADA_FUNDOS_QUAISQUER_OUTROS_MECANISMOS_COBERTURA_RISCO_CREDITO_ART37 = (
        "GARANTIA_PRESTADA_FUNDOS_QUAISQUER_OUTROS_MECANISMOS_COBERTURA_RISCO_CREDITO_ART_37"
    )
    GARANTIA_PRESTADA_TESOURO_NACIONAL_OU_BACEN_ART37BENS_DIREITOS_INTEGRANTES_PATRIMONIO_AFETACAO = (
        "GARANTIA_PRESTADA_TESOURO_NACIONAL_OU_BACEN_ART_37_BENS_DIREITOS_INTEGRANTES_PATRIMONIO_AFETACAO"
    )
    IMOVEIS = "IMOVEIS"
    IMOVEIS_RESIDENCIAIS = "IMOVEIS_RESIDENCIAIS"
    MITIGADORAS = "MITIGADORAS"
    MUNICIPAL = "MUNICIPAL"
    NAO_MITIGADORAS = "NAO_MITIGADORAS"
    NOTAS_PROMISSORIAS_OUTROS_DIREITOS_CREDITO = "NOTAS_PROMISSORIAS_OUTROS_DIREITOS_CREDITO"
    OUTRAS = "OUTRAS"
    OUTROS = "OUTROS"
    OUTROS_BENS = "OUTROS_BENS"
    OUTROS_GRAUS = "OUTROS_GRAUS"
    OUTROS_IMOVEIS = "OUTROS_IMOVEIS"
    OUTROS_SEGUROS_ASSEMELHADOS = "OUTROS_SEGUROS_ASSEMELHADOS"
    PESSOA_FISICA = "PESSOA_FISICA"
    PESSOA_FISICA_EXTERIOR = "PESSOA_FISICA_EXTERIOR"
    PESSOA_JURIDICA = "PESSOA_JURIDICA"
    PESSOA_JURIDICA_EXTERIOR = "PESSOA_JURIDICA_EXTERIOR"
    PRIMEIRO_GRAU_BENS_DIREITOS_INTEGRANTES_PATRIMONIO_AFETACAO = (
        "PRIMEIRO_GRAU_BENS_DIREITOS_INTEGRANTES_PATRIMONIO_AFETACAO"
    )
    PRIMEIRO_GRAU_IMOVEIS_RESIDENCIAIS = "PRIMEIRO_GRAU_IMOVEIS_RESIDENCIAIS"
    PRIMEIRO_GRAU_OUTROS = "PRIMEIRO_GRAU_OUTROS"
    PRODUTOS_AGROPECUARIOS_COM_WARRANT = "PRODUTOS_AGROPECUARIOS_COM_WARRANT"
    PRODUTOS_AGROPECUARIOS_SEM_WARRANT = "PRODUTOS_AGROPECUARIOS_SEM_WARRANT"
    SBCE_SOCIEDADE_BRASILEIRA_CREDITO_EXPORTACAO = "SBCE_SOCIEDADE_BRASILEIRA_CREDITO_EXPORTAÇÃO"
    SEGURO_RURAL = "SEGURO_RURAL"
    TRIBUTOS_RECEITAS_ORCAMENTARIAS = "TRIBUTOS_RECEITAS_ORCAMENTARIAS"
    VEICULOS = "VEICULOS"
    VEICULOS_AUTOMOTORES = "VEICULOS_AUTOMOTORES"

    def visit(
        self,
        acoes_debentures: typing.Callable[[], T_Result],
        aplicacoes_financeiras_renda_fixa: typing.Callable[[], T_Result],
        aplicacoes_financeiras_renda_variavel: typing.Callable[[], T_Result],
        apolices_credito_exportacao: typing.Callable[[], T_Result],
        ccr_convenio_creditos_reciprocos: typing.Callable[[], T_Result],
        cheques: typing.Callable[[], T_Result],
        civil: typing.Callable[[], T_Result],
        direitos_sobre_alugueis: typing.Callable[[], T_Result],
        depositos_a_vista_a_prazo_poupanca_ouro_titulos_publicos_federais_art36: typing.Callable[[], T_Result],
        deposito_titulos_emitidos_entidades_art23: typing.Callable[[], T_Result],
        duplicatas: typing.Callable[[], T_Result],
        emd_entidades_multilaterais_desenvolvimento_art37: typing.Callable[[], T_Result],
        equipamentos: typing.Callable[[], T_Result],
        estadual_ou_distrital: typing.Callable[[], T_Result],
        fatura_cartao_credito: typing.Callable[[], T_Result],
        federal: typing.Callable[[], T_Result],
        fcvs_fundo_compensacao_variacoes_salariais: typing.Callable[[], T_Result],
        fgi_fundo_garantidor_investimentos: typing.Callable[[], T_Result],
        fgpc_fundo_garantia_promocao_competit: typing.Callable[[], T_Result],
        fgts_fundo_garantia_tempo_servico: typing.Callable[[], T_Result],
        fundo_garantidor_aval: typing.Callable[[], T_Result],
        garantia_prestada_fgpc_lei9531art37: typing.Callable[[], T_Result],
        garantia_prestada_fundos_quaisquer_outros_mecanismos_cobertura_risco_credito_art37: typing.Callable[
            [], T_Result
        ],
        garantia_prestada_tesouro_nacional_ou_bacen_art37bens_direitos_integrantes_patrimonio_afetacao: typing.Callable[
            [], T_Result
        ],
        imoveis: typing.Callable[[], T_Result],
        imoveis_residenciais: typing.Callable[[], T_Result],
        mitigadoras: typing.Callable[[], T_Result],
        municipal: typing.Callable[[], T_Result],
        nao_mitigadoras: typing.Callable[[], T_Result],
        notas_promissorias_outros_direitos_credito: typing.Callable[[], T_Result],
        outras: typing.Callable[[], T_Result],
        outros: typing.Callable[[], T_Result],
        outros_bens: typing.Callable[[], T_Result],
        outros_graus: typing.Callable[[], T_Result],
        outros_imoveis: typing.Callable[[], T_Result],
        outros_seguros_assemelhados: typing.Callable[[], T_Result],
        pessoa_fisica: typing.Callable[[], T_Result],
        pessoa_fisica_exterior: typing.Callable[[], T_Result],
        pessoa_juridica: typing.Callable[[], T_Result],
        pessoa_juridica_exterior: typing.Callable[[], T_Result],
        primeiro_grau_bens_direitos_integrantes_patrimonio_afetacao: typing.Callable[[], T_Result],
        primeiro_grau_imoveis_residenciais: typing.Callable[[], T_Result],
        primeiro_grau_outros: typing.Callable[[], T_Result],
        produtos_agropecuarios_com_warrant: typing.Callable[[], T_Result],
        produtos_agropecuarios_sem_warrant: typing.Callable[[], T_Result],
        sbce_sociedade_brasileira_credito_exportacao: typing.Callable[[], T_Result],
        seguro_rural: typing.Callable[[], T_Result],
        tributos_receitas_orcamentarias: typing.Callable[[], T_Result],
        veiculos: typing.Callable[[], T_Result],
        veiculos_automotores: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancingsWarrantiesWarrantySubType.ACOES_DEBENTURES:
            return acoes_debentures()
        if self is FinancingsWarrantiesWarrantySubType.APLICACOES_FINANCEIRAS_RENDA_FIXA:
            return aplicacoes_financeiras_renda_fixa()
        if self is FinancingsWarrantiesWarrantySubType.APLICACOES_FINANCEIRAS_RENDA_VARIAVEL:
            return aplicacoes_financeiras_renda_variavel()
        if self is FinancingsWarrantiesWarrantySubType.APOLICES_CREDITO_EXPORTACAO:
            return apolices_credito_exportacao()
        if self is FinancingsWarrantiesWarrantySubType.CCR_CONVENIO_CREDITOS_RECIPROCOS:
            return ccr_convenio_creditos_reciprocos()
        if self is FinancingsWarrantiesWarrantySubType.CHEQUES:
            return cheques()
        if self is FinancingsWarrantiesWarrantySubType.CIVIL:
            return civil()
        if self is FinancingsWarrantiesWarrantySubType.DIREITOS_SOBRE_ALUGUEIS:
            return direitos_sobre_alugueis()
        if (
            self
            is FinancingsWarrantiesWarrantySubType.DEPOSITOS_A_VISTA_A_PRAZO_POUPANCA_OURO_TITULOS_PUBLICOS_FEDERAIS_ART36
        ):
            return depositos_a_vista_a_prazo_poupanca_ouro_titulos_publicos_federais_art36()
        if self is FinancingsWarrantiesWarrantySubType.DEPOSITO_TITULOS_EMITIDOS_ENTIDADES_ART23:
            return deposito_titulos_emitidos_entidades_art23()
        if self is FinancingsWarrantiesWarrantySubType.DUPLICATAS:
            return duplicatas()
        if self is FinancingsWarrantiesWarrantySubType.EMD_ENTIDADES_MULTILATERAIS_DESENVOLVIMENTO_ART37:
            return emd_entidades_multilaterais_desenvolvimento_art37()
        if self is FinancingsWarrantiesWarrantySubType.EQUIPAMENTOS:
            return equipamentos()
        if self is FinancingsWarrantiesWarrantySubType.ESTADUAL_OU_DISTRITAL:
            return estadual_ou_distrital()
        if self is FinancingsWarrantiesWarrantySubType.FATURA_CARTAO_CREDITO:
            return fatura_cartao_credito()
        if self is FinancingsWarrantiesWarrantySubType.FEDERAL:
            return federal()
        if self is FinancingsWarrantiesWarrantySubType.FCVS_FUNDO_COMPENSACAO_VARIACOES_SALARIAIS:
            return fcvs_fundo_compensacao_variacoes_salariais()
        if self is FinancingsWarrantiesWarrantySubType.FGI_FUNDO_GARANTIDOR_INVESTIMENTOS:
            return fgi_fundo_garantidor_investimentos()
        if self is FinancingsWarrantiesWarrantySubType.FGPC_FUNDO_GARANTIA_PROMOCAO_COMPETIT:
            return fgpc_fundo_garantia_promocao_competit()
        if self is FinancingsWarrantiesWarrantySubType.FGTS_FUNDO_GARANTIA_TEMPO_SERVICO:
            return fgts_fundo_garantia_tempo_servico()
        if self is FinancingsWarrantiesWarrantySubType.FUNDO_GARANTIDOR_AVAL:
            return fundo_garantidor_aval()
        if self is FinancingsWarrantiesWarrantySubType.GARANTIA_PRESTADA_FGPC_LEI9531ART37:
            return garantia_prestada_fgpc_lei9531art37()
        if (
            self
            is FinancingsWarrantiesWarrantySubType.GARANTIA_PRESTADA_FUNDOS_QUAISQUER_OUTROS_MECANISMOS_COBERTURA_RISCO_CREDITO_ART37
        ):
            return garantia_prestada_fundos_quaisquer_outros_mecanismos_cobertura_risco_credito_art37()
        if (
            self
            is FinancingsWarrantiesWarrantySubType.GARANTIA_PRESTADA_TESOURO_NACIONAL_OU_BACEN_ART37BENS_DIREITOS_INTEGRANTES_PATRIMONIO_AFETACAO
        ):
            return garantia_prestada_tesouro_nacional_ou_bacen_art37bens_direitos_integrantes_patrimonio_afetacao()
        if self is FinancingsWarrantiesWarrantySubType.IMOVEIS:
            return imoveis()
        if self is FinancingsWarrantiesWarrantySubType.IMOVEIS_RESIDENCIAIS:
            return imoveis_residenciais()
        if self is FinancingsWarrantiesWarrantySubType.MITIGADORAS:
            return mitigadoras()
        if self is FinancingsWarrantiesWarrantySubType.MUNICIPAL:
            return municipal()
        if self is FinancingsWarrantiesWarrantySubType.NAO_MITIGADORAS:
            return nao_mitigadoras()
        if self is FinancingsWarrantiesWarrantySubType.NOTAS_PROMISSORIAS_OUTROS_DIREITOS_CREDITO:
            return notas_promissorias_outros_direitos_credito()
        if self is FinancingsWarrantiesWarrantySubType.OUTRAS:
            return outras()
        if self is FinancingsWarrantiesWarrantySubType.OUTROS:
            return outros()
        if self is FinancingsWarrantiesWarrantySubType.OUTROS_BENS:
            return outros_bens()
        if self is FinancingsWarrantiesWarrantySubType.OUTROS_GRAUS:
            return outros_graus()
        if self is FinancingsWarrantiesWarrantySubType.OUTROS_IMOVEIS:
            return outros_imoveis()
        if self is FinancingsWarrantiesWarrantySubType.OUTROS_SEGUROS_ASSEMELHADOS:
            return outros_seguros_assemelhados()
        if self is FinancingsWarrantiesWarrantySubType.PESSOA_FISICA:
            return pessoa_fisica()
        if self is FinancingsWarrantiesWarrantySubType.PESSOA_FISICA_EXTERIOR:
            return pessoa_fisica_exterior()
        if self is FinancingsWarrantiesWarrantySubType.PESSOA_JURIDICA:
            return pessoa_juridica()
        if self is FinancingsWarrantiesWarrantySubType.PESSOA_JURIDICA_EXTERIOR:
            return pessoa_juridica_exterior()
        if self is FinancingsWarrantiesWarrantySubType.PRIMEIRO_GRAU_BENS_DIREITOS_INTEGRANTES_PATRIMONIO_AFETACAO:
            return primeiro_grau_bens_direitos_integrantes_patrimonio_afetacao()
        if self is FinancingsWarrantiesWarrantySubType.PRIMEIRO_GRAU_IMOVEIS_RESIDENCIAIS:
            return primeiro_grau_imoveis_residenciais()
        if self is FinancingsWarrantiesWarrantySubType.PRIMEIRO_GRAU_OUTROS:
            return primeiro_grau_outros()
        if self is FinancingsWarrantiesWarrantySubType.PRODUTOS_AGROPECUARIOS_COM_WARRANT:
            return produtos_agropecuarios_com_warrant()
        if self is FinancingsWarrantiesWarrantySubType.PRODUTOS_AGROPECUARIOS_SEM_WARRANT:
            return produtos_agropecuarios_sem_warrant()
        if self is FinancingsWarrantiesWarrantySubType.SBCE_SOCIEDADE_BRASILEIRA_CREDITO_EXPORTACAO:
            return sbce_sociedade_brasileira_credito_exportacao()
        if self is FinancingsWarrantiesWarrantySubType.SEGURO_RURAL:
            return seguro_rural()
        if self is FinancingsWarrantiesWarrantySubType.TRIBUTOS_RECEITAS_ORCAMENTARIAS:
            return tributos_receitas_orcamentarias()
        if self is FinancingsWarrantiesWarrantySubType.VEICULOS:
            return veiculos()
        if self is FinancingsWarrantiesWarrantySubType.VEICULOS_AUTOMOTORES:
            return veiculos_automotores()
