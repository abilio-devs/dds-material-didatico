// Passo 6: agregação (o GROUP BY do MongoDB).
use helpdesk
db.chamados.aggregate([ { $group: { _id: "$status", total: { $sum: 1 } } }, { $sort: { total: -1 } } ])
db.chamados.aggregate([
  { $match: { status: "fechado" } },
  { $group: { _id: "$categoria", fechados: { $sum: 1 },
              horas: { $avg: { $divide: [ { $subtract: ["$data_fechamento", "$data_abertura"] }, 3600000 ] } } } },
  { $project: { fechados: 1, horas: { $round: ["$horas", 1] } } },
  { $sort: { horas: -1 } }
])
db.chamados.aggregate([
  { $unwind: "$tecnicos" },
  { $group: { _id: "$tecnicos.nome", atendimentos: { $sum: 1 } } },
  { $sort: { atendimentos: -1, _id: 1 } }
])
db.chamados.aggregate([
  { $match: { nivel_prioridade: "alta" } },
  { $unwind: "$tecnicos" },
  { $group: { _id: "$tecnicos.nome", altas: { $sum: 1 } } },
  { $match: { altas: { $gte: 3 } } },
  { $sort: { altas: -1, _id: 1 } }
])
db.chamados.aggregate([ { $group: { _id: { $dateToString: { format: "%Y-%m", date: "$data_abertura" } }, chamados: { $sum: 1 } } }, { $sort: { _id: 1 } } ])
db.chamados.aggregate([ { $group: { _id: "$status", total: { $sum: 1 } } }, { $match: { status: "fechado" } } ])
db.chamados.aggregate([ { $group: { _id: "status", total: { $sum: 1 } } } ])
db.chamados.aggregate([ { $group: { _id: "$categoria", total: { $sum: 1 } } }, { $sort: { total: -1, _id: 1 } } ])
