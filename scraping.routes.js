// routes/scraping.routes.js

const express    = require("express");
const router     = express.Router();
const controller = require("../controllers/scraping.controller");

// POST /api/scraping        → dispara o scraping e retorna os dados
router.post("/", controller.iniciarScraping);

// GET  /api/scraping/status/:jobId → consulta status de um job
router.get("/status/:jobId", controller.consultarStatus);

module.exports = router;