import scrapy


class DifalSpider(scrapy.Spider):
    name = "difal"
    start_urls = ["https://dfe-portal.svrs.rs.gov.br/Difal/Aliquotas"]

    def parse(self, response):
        # DEBUG: Verificar se a estrutura da página é a esperada antes de tentar extrair os dados
        print("=== DEBUG ===")
        print(f"URL final: {response.url}")
        print(f"Status: {response.status}")
        print(f"tabelaExpansiva: {bool(response.css('table#tabelaExpansiva'))}")
        print(f"tr CodUf: {len(response.css('tr[data-target^=\"#CodUf-\"]'))}")
        print(f"HTML recebido (primeiros 500): {response.text[:500]}")
        print("=============")
        # Nível 1: cada linha de UF tem data-target começando com #CodUf-
        for tr_uf in response.css("tr[data-target^='#CodUf-']"):

            # Nome do estado: último <td> da própria linha de UF
            estado = tr_uf.css("td:last-child::text").get(default="").strip()

            # Próxima <tr> contém o div colapsável com a inner table de mercadorias
            tr_conteudo_uf = tr_uf.xpath("following-sibling::tr[1]")

            # Nível 2: cada linha de mercadoria dentro da inner table
            for tr_merc in tr_conteudo_uf.css("tr.accordion-toggle"):

                # Nome da mercadoria: último <td> da linha
                categoria = " ".join(
                    tr_merc.css("td:last-child *::text").getall()
                ).strip()

                # Próxima <tr> contém o div colapsável com a tabela de detalhes
                tr_conteudo_merc = tr_merc.xpath("following-sibling::tr[1]")

                # Nível 3: tabela de detalhes (NCM, alíquota, fundo, observação, data)
                ncm           = ""
                aliquota      = ""
                fundo_pobreza = ""
                observacao    = ""
                data          = ""

                for tr_detalhe in tr_conteudo_merc.css("div.collapse table tr"):

                    tds = tr_detalhe.css("td")

                    if len(tds) < 2:
                        continue

                    label = tds[0].css("::text").get(default="").strip()

                    valor = " ".join(
                        tds[-1].css("*::text").getall()
                    ).strip()

                    if "NCM" in label:
                        ncm = valor
                    elif "Alíquota interna" in label:
                        aliquota = valor
                    elif "Fundo de Combate" in label:
                        fundo_pobreza = valor
                    elif "Observação" in label:
                        # Observação pode ter múltiplos nós de texto (links, spans)
                        observacao = " ".join(
                            tds[-1].css("::text").getall()
                        ).strip()
                    elif "Data" in label:
                        data = valor

                if estado and categoria and aliquota:
                    yield {
                        "estado":        estado,
                        "categoria":     categoria,
                        "ncm":           ncm or None,
                        "aliquota":      aliquota,
                        "fundo_pobreza": fundo_pobreza or None,
                        "observacao":    observacao or None,
                        "data":          data or None,
                    }