// Capítulo BD11, Passo 5: as mesmas perguntas no MongoDB (rode no mongosh, no seu banco).
// use helpdesk

// 5.1 Quantas leituras e um documento
db.leituras.countDocuments()

db.leituras.findOne({ codigo_sessao: "2026-12-08-lab2", t_s: 1800 }, { _id: 0 })

// 5.2 A janela de 1 minuto (a consulta 4.2), com o índice da data_hora
db.leituras.countDocuments({ data_hora: { $gte: ISODate("2026-12-08T13:40:00Z"), $lt: ISODate("2026-12-08T13:41:00Z") } })

// 5.3 Por hora, um documento por leitura: o $dateTrunc é o date_trunc do PostgreSQL
db.leituras.aggregate([
  { $group: {
      _id: { $dateTrunc: { date: "$data_hora", unit: "hour" } },
      leituras: { $sum: 1 },
      media: { $avg: "$temp_c" },
      minima: { $min: "$temp_c" },
      maxima: { $max: "$temp_c" },
      alertas: { $sum: { $cond: ["$alerta", 1, 0] } } } },
  { $set: { media: { $round: ["$media", 1] } } },
  { $sort: { _id: 1 } }
])

// 5.4 O balde de um minuto
db.leituras_minuto.countDocuments()

db.leituras_minuto.findOne({ codigo_sessao: "2026-12-08-lab2", minuto: ISODate("2026-12-08T13:40:00Z") }, { _id: 0, leituras: { $slice: 2 } })

// 5.5 Por hora, com os baldes: a média é a soma das somas dividida pela soma dos n
db.leituras_minuto.aggregate([
  { $group: {
      _id: { $dateTrunc: { date: "$minuto", unit: "hour" } },
      leituras: { $sum: "$n" },
      soma: { $sum: "$temp_soma" },
      minima: { $min: "$temp_min" },
      maxima: { $max: "$temp_max" },
      alertas: { $sum: "$alertas" } } },
  { $project: { leituras: 1, media: { $round: [{ $divide: ["$soma", "$leituras"] }, 1] },
                minima: 1, maxima: 1, alertas: 1 } },
  { $sort: { _id: 1 } }
])

// 5.6 A coleção de série temporal (o próprio MongoDB faz os baldes)
db.createCollection("leituras_ts_teste", { timeseries: { timeField: "data_hora", metaField: "sessao", granularity: "seconds" } })

db.leituras_ts_teste.insertOne({ data_hora: ISODate("2026-12-18T13:20:00Z"), sessao: { codigo: "2026-12-18-lab2", local: "Lab 2" }, temp_c: 27.6, umid_pct: 53.8, luz_pct: 64, ventilador: false, alerta: false })

db.leituras_ts_teste.find({}, { _id: 0 })

db.leituras_ts_teste.drop()

db.leituras_ts.countDocuments()

db.leituras_ts.createIndex({ "sessao.codigo": 1, data_hora: 1 }, { unique: true })

db.leituras_ts.aggregate([
  { $match: { "sessao.codigo": "2026-12-17-lab2" } },
  { $group: { _id: { $dateTrunc: { date: "$data_hora", unit: "hour" } },
              media: { $avg: "$temp_c" }, alertas: { $sum: { $cond: ["$alerta", 1, 0] } } } },
  { $set: { media: { $round: ["$media", 1] } } },
  { $sort: { _id: 1 } }
])

// 5.7 Alertas por sessão (a mesma pergunta da 4.5)
db.leituras.aggregate([
  { $match: { alerta: true } },
  { $group: { _id: "$codigo_sessao", alertas: { $sum: 1 } } },
  { $sort: { _id: 1 } }
])

