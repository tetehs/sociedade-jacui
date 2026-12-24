from flask import Blueprint, Flask, render_template

from .conteudo import (
    DIRETORIA,
    ENTIDADE,
    ETAPAS_ORLA,
    FRENTES_ATUACAO,
    KIT_MARCA,
    LINHA_DO_TEMPO,
    NUMEROS_REAIS,
    PARCEIROS,
    PENDENCIAS_CONFIRMACAO,
    RECURSOS_TRANSPARENCIA,
    SEMANAS_JACUI,
)

sojapa_bp = Blueprint("sojapa", __name__)


@sojapa_bp.app_context_processor
def injetar_dados_globais():
    return {"entidade": ENTIDADE}


@sojapa_bp.route("/")
def inicio():
    return render_template(
        "index.html",
        pagina_ativa="inicio",
        numeros=NUMEROS_REAIS,
        frentes=FRENTES_ATUACAO,
        etapas_recentes=ETAPAS_ORLA[-3:],
    )


@sojapa_bp.route("/projeto-orla")
def projeto_orla():
    return render_template(
        "orla.html",
        pagina_ativa="orla",
        etapas=ETAPAS_ORLA,
    )


@sojapa_bp.route("/semana-e-acoes")
def acoes():
    return render_template(
        "acoes.html",
        pagina_ativa="acoes",
        semanas=SEMANAS_JACUI,
        numeros=NUMEROS_REAIS,
    )


@sojapa_bp.route("/institucional")
def institucional():
    return render_template(
        "institucional.html",
        pagina_ativa="institucional",
        diretoria=DIRETORIA,
        linha_do_tempo=LINHA_DO_TEMPO,
        recursos=RECURSOS_TRANSPARENCIA,
        parceiros=PARCEIROS,
        kit_marca=KIT_MARCA,
    )


@sojapa_bp.route("/participe")
def participe():
    return render_template(
        "participe.html",
        pagina_ativa="participe",
        pendencias=PENDENCIAS_CONFIRMACAO,
    )


def registrar_rotas(app: Flask) -> None:
    app.register_blueprint(sojapa_bp)
