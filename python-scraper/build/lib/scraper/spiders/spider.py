import scrapy
import re


class DifalSpider(scrapy.Spider):
    name = "difal"
    start_urls = ["https://dfe-portal.svrs.rs.gov.br/Difal/aliquotas"]

    def parse(self, response):
        tabela_principal = response.css("table")[0]

        estado_atual = None
        tipo_atual   = None

        for row in tabela_principal.css("tr"):
            celulas = row.css("td")

            if not celulas:
                continue

            # ── Detecta ESTADO ───────────────────────────────────────────────
            if len(celulas) == 2:
                texto = " ".join(celulas[1].css("::text").getall()).strip()
                if texto and len(texto) < 40 and not any(
                    kw in texto for kw in ["NCM", "Alíquota", "Fundo", "Data", "%"]
                ):
                    estado_atual = texto
                    tipo_atual   = None
                    continue

            # ── Detecta TIPO (Mercadoria / Serviço) ──────────────────────────
            if len(celulas) == 3:
                texto = " ".join(celulas[1].css("::text").getall()).strip()
                if texto and len(texto) < 50:
                    tipo_atual = texto
                    continue

            # ── Extrai CATEGORIAS das subtabelas ─────────────────────────────
            for subtabela in row.css("table"):
                yield from self._extrair_categoria(subtabela, estado_atual, tipo_atual)

    def _extrair_categoria(self, tabela, estado, tipo):
        categoria     = None
        ncm           = None
        aliquota      = None
        fundo_pobreza = None
        observacao    = None
        data          = None

        for row in tabela.css("tr"):
            celulas = row.css("td")
            textos  = [" ".join(c.css("::text").getall()).strip() for c in celulas]
            textos  = [t for t in textos if t]

            if not textos:
                continue

            if categoria is None and len(textos) == 1:
                categoria = textos[0]
                continue

            if len(textos) >= 2:
                chave = textos[0]
                valor = textos[1]

                if re.search(r"NCM", chave, re.I):
                    ncm = valor or None
                elif re.search(r"Alíquota interna", chave, re.I):
                    aliquota = valor or None
                elif re.search(r"Fundo de Combate", chave, re.I):
                    fundo_pobreza = valor or None
                elif re.search(r"Observa", chave, re.I):
                    observacao = valor or None
                elif re.search(r"Data", chave, re.I):
                    data = valor or None

        if estado and categoria and aliquota:
            yield {
                "estado":        estado,
                "tipo":          tipo,
                "categoria":     categoria,
                "ncm":           ncm,
                "aliquota":      aliquota,
                "fundo_pobreza": fundo_pobreza,
                "observacao":    observacao,
                "data":          data,
            }