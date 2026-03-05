# Python Spider – Coletor de Alíquotas DIFAL

# ⚠️ Atenção!
O projeto ainda está em desenvolvimento. Pretende-se coletar dados de outras tabelas da Receita Federal referentes aos impostos em cima de notas fiscais de produtos (ICMS, IPI, TIPI, PIS, COFINS etc).

O projeto faz parte de uma API que realiza os cálculos desses impostos de forma automatica e retorna somente aquilo que interessa ao usuário. 

Tudo isso faz parte de um sistema maior chamado FiscalizeJá, um sistema web de cálculos de impostos tributários e simulações para poder diminuir, de formas legais, os impostos pagos pelo comerciante. O sistema ainda é um projeto que está em desenvolvimento.

Este projeto contém um **script de web scraping desenvolvido com Scrapy** para coletar automaticamente dados de alíquotas DIFAL diretamente do portal da SEFAZ.

O objetivo é **extrair informações fiscais estruturadas** (estado, categoria de produto, NCM, alíquota interna, fundo de pobreza, observações e data) e salvá-las em **arquivos JSON**, que podem ser utilizados posteriormente por uma API de cálculo tributário ou outros sistemas.

---

# 📦 Estrutura do Projeto

```
pythonSpider/
│
├── python-scraper/
│   ├── scraper/
│   │   ├── spiders/
│   │   │   └── spider.py
│   │   ├── settings.py
│   │   └── __init__.py
│   │
│   ├── resultados/
│   │   └── (arquivos JSON gerados automaticamente)
│   │
│   ├── scrapy.cfg
│   └── setup.py
│
├── scraping.routes.js
├── scraping.service.js
└── README.md
```

### Descrição das principais pastas

**python-scraper/**

* Contém o projeto Scrapy responsável pela coleta de dados.

**scraper/spiders/**

* Contém os spiders que executam o scraping.

**resultados/**

* Pasta onde os arquivos JSON gerados pelo scraper são armazenados.

**scraping.routes.js / scraping.service.js**

* Arquivos de integração com um backend (ex: Node.js) para executar o scraper via API.

---

# ⚙️ Requisitos

Antes de executar o projeto, é necessário ter instalado:

* Python **3.9 ou superior**
* pip
* Ambiente virtual (recomendado)

-> durante o desenvolvimento foram encontrados problemas de versões superiores do Python acima de 3.11 estarem conflitando com as versões do Scrapy e Node.js, então recomendo o download do Python 3.11

---

# 🚀 Instalação

### 1️⃣ Clone o repositório

```
git clone https://github.com/YasminGZaratim/pythonSpider.git
cd pythonSpider/python-scraper
```

---

### 2️⃣ Crie um ambiente virtual

Windows:

```
python -m venv venv
venv\Scripts\activate
```

Linux / Mac:

```
python3 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Instale as dependências

```
pip install scrapy
```

Se o projeto tiver um `requirements.txt`, utilize:

```
pip install -r requirements.txt
```

---

# ▶️ Executando o Spider

Para iniciar o scraping, execute:

```
scrapy crawl difal
```

Este comando irá:

1. Acessar o portal da SEFAZ.
2. Percorrer a tabela de estados.
3. Expandir as categorias de mercadorias.
4. Extrair os detalhes de tributação.
5. Gerar um arquivo JSON com os dados coletados.

---

# 📄 Saída dos Dados

Os resultados são automaticamente salvos na pasta:

```
python-scraper/resultados/
```

Os arquivos seguem o padrão:

```
difal_YYYY-MM-DDTHH-MM-SS.json
```

Exemplo de saída:

```
resultados/
   difal_2026-03-05T15-30-10.json
```

---

# 📊 Estrutura do JSON Gerado

Cada registro contém:

```
{
  "estado": "São Paulo",
  "categoria": "Eletrônicos",
  "ncm": "8517.62.59",
  "aliquota": "18%",
  "fundo_pobreza": "2%",
  "observacao": "Aplicável conforme legislação estadual",
  "data": "01/01/2024"
}
```

---

# 🔎 Como o Spider Funciona

O scraper percorre a página em **três níveis hierárquicos**:

1️⃣ **Estados (UF)**
Cada linha representa um estado.

2️⃣ **Categorias de Mercadorias**
Dentro de cada estado existem categorias de produtos.

3️⃣ **Tabela de Detalhes**
Para cada categoria são coletados:

* NCM
* Alíquota interna
* Fundo de combate à pobreza
* Observações
* Data de vigência

Esses dados são então convertidos para JSON.

---

# 🧪 Debug do Scraper

Durante a execução o script imprime algumas informações úteis no console:

* URL acessada
* Status da resposta
* Verificação da estrutura da tabela
* Quantidade de linhas encontradas

Isso ajuda a identificar mudanças na estrutura do site.

---

# 🧠 Possíveis Usos

Este scraper pode ser utilizado para:

* alimentar **APIs de cálculo tributário**
* atualizar **bases fiscais automaticamente**
* construir **sistemas de consulta tributária**
* automatizar atualização de **alíquotas DIFAL**

---

# ⚠️ Observações Importantes

* A estrutura do site pode mudar ao longo do tempo.
* Caso isso aconteça, os seletores CSS do spider podem precisar de ajustes.
* Sempre verifique se a coleta de dados está de acordo com os termos de uso do site.

---

# 📜 Licença

Este projeto é de uso livre para fins educacionais e de desenvolvimento.

---

# ❤️ Autores

Desenvolvido com amor por Yasmin Gonçalves Zaratim - estudante de Ciência da Computação, tecnóloga em Desenvolvimento de Sistemas e futura fundadora do Projeto EIDOS.