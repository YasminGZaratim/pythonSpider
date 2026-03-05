// services/scraping.service.js
// Responsável por se comunicar com o Scrapyd e ler os dados coletados

const fs   = require("fs");
const path = require("path");

const SCRAPYD_URL       = process.env.SCRAPYD_URL || "http://localhost:6800";
const PROJETO           = "scraper";
const SPIDER            = "generico";
const POLLING_INTERVAL  = 2000;   // verifica status a cada 2s
const POLLING_TIMEOUT   = 120000; // desiste após 2 minutos
const RESULTADOS_DIR    = process.env.RESULTADOS_DIR ||
  path.join(__dirname, "../../python-scraper/resultados");


// ─── Scrapyd: agendar job ─────────────────────────────────────────────────────

async function agendarJob(url, profundidade = 1) {
  const body = new URLSearchParams({
    project:      PROJETO,
    spider:       SPIDER,
    url,
    profundidade: String(profundidade),
  });

  const res  = await fetch(`${SCRAPYD_URL}/schedule.json`, { method: "POST", body });
  const data = await res.json();

  if (data.status !== "ok") {
    throw new Error(`Scrapyd recusou o job: ${JSON.stringify(data)}`);
  }

  return data.jobid;
}


// ─── Scrapyd: consultar status ────────────────────────────────────────────────

async function consultarStatus(jobId) {
  const res  = await fetch(`${SCRAPYD_URL}/listjobs.json?project=${PROJETO}`);
  const data = await res.json();

  if (data.status !== "ok") throw new Error("Erro ao consultar jobs no Scrapyd");

  if (data.pending.some(j  => j.id === jobId)) return "pending";
  if (data.running.some(j  => j.id === jobId)) return "running";
  if (data.finished.some(j => j.id === jobId)) return "finished";

  throw new Error(`Job ${jobId} não encontrado`);
}


// ─── Ler resultado do arquivo JSON gerado pelo Scrapy ─────────────────────────

function lerResultado(jobId) {
  // O Scrapy gera arquivos no formato: generico_TIMESTAMP.json
  const arquivos = fs.readdirSync(RESULTADOS_DIR)
    .filter(f => f.endsWith(".json"))
    .map(f => ({
      nome: f,
      caminho: path.join(RESULTADOS_DIR, f),
      modificado: fs.statSync(path.join(RESULTADOS_DIR, f)).mtimeMs,
    }))
    .sort((a, b) => b.modificado - a.modificado); // mais recente primeiro

  if (arquivos.length === 0) {
    throw new Error("Nenhum arquivo de resultado encontrado");
  }

  const conteudo = fs.readFileSync(arquivos[0].caminho, "utf8");
  return JSON.parse(conteudo);
}


// ─── Função principal: scraping completo com polling ─────────────────────────

async function executarScraping(url, profundidade = 1) {
  const jobId = await agendarJob(url, profundidade);
  console.log(`[Scraper] Job agendado: ${jobId}`);

  const inicio = Date.now();

  // Aguarda o job terminar via polling
  await new Promise((resolve, reject) => {
    const intervalo = setInterval(async () => {
      try {
        const status = await consultarStatus(jobId);
        console.log(`[Scraper] Status: ${status}`);

        if (status === "finished") {
          clearInterval(intervalo);
          resolve();
        }

        if (Date.now() - inicio > POLLING_TIMEOUT) {
          clearInterval(intervalo);
          reject(new Error(`Timeout: job ${jobId} demorou mais de ${POLLING_TIMEOUT / 1000}s`));
        }
      } catch (err) {
        clearInterval(intervalo);
        reject(err);
      }
    }, POLLING_INTERVAL);
  });

  // Lê e retorna os dados coletados
  const dados = lerResultado(jobId);
  console.log(`[Scraper] Coletados ${dados.length} itens`);
  return { jobId, total: dados.length, dados };
}


module.exports = { agendarJob, consultarStatus, lerResultado, executarScraping };