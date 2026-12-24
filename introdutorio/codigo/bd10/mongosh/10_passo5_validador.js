// Passo 5: sem esquema, sem rede de proteção. E o validador.
use helpdesk
db.chamados.insertOne({ numero: 81, descricao: "Monitor piscando", sala: "204", stauts: "aberto", nivel_prioridade: "média", data_abertura: ISODate("2026-12-21T10:00:00Z") })
db.chamados.insertOne({ numero: 82, descricao: "Computador 3 travando", sala: "lab 3", status: "Aberto", nivel_prioridade: "urgente", data_abertura: "21/12/2026", tecnicos: [ { matricula_tecnico: "T-099", nome: "Ninguém" } ] })
db.chamados.insertOne({ numero: 4, descricao: "Chamado repetido", sala: "105", status: "aberto", nivel_prioridade: "alta", data_abertura: ISODate("2026-12-21T10:30:00Z") })
db.chamados.countDocuments({ status: "aberto" })
db.chamados.countDocuments({ numero: 4 })
db.chamados.deleteMany({ $or: [ { numero: { $gt: 80 } }, { descricao: "Chamado repetido" } ] })
db.chamados.createIndex({ numero: 1 }, { unique: true })
db.chamados.insertOne({ numero: 4, descricao: "Chamado repetido", sala: "105", status: "aberto", nivel_prioridade: "alta", data_abertura: ISODate("2026-12-21T10:30:00Z") })
db.runCommand({
  collMod: "chamados",
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["numero", "descricao", "sala", "status", "nivel_prioridade", "data_abertura"],
    properties: {
      numero: { bsonType: "int", minimum: 1 },
      descricao: { bsonType: "string", minLength: 3 },
      sala: { bsonType: "string" },
      status: { enum: ["aberto", "em atendimento", "fechado"] },
      nivel_prioridade: { enum: ["alta", "média", "baixa"] },
      data_abertura: { bsonType: "date" },
      data_fechamento: { bsonType: "date" },
      tecnicos: { bsonType: "array", items: { bsonType: "object", required: ["matricula_tecnico"],
                  properties: { matricula_tecnico: { bsonType: "string", pattern: "^T-[0-9]{3}$" } } } },
      andamentos: { bsonType: "array" }
    }
  } }
})
db.chamados.insertOne({ numero: 81, descricao: "Monitor piscando", sala: "204", stauts: "aberto", nivel_prioridade: "média", data_abertura: ISODate("2026-12-21T10:00:00Z") })
db.chamados.insertOne({ numero: 82, descricao: "Computador 3 travando", sala: "Lab 3", status: "aberto", nivel_prioridade: "urgente", data_abertura: ISODate("2026-12-21T10:10:00Z") })
db.chamados.updateOne({ numero: 80 }, { $set: { status: "Fechado" } })
db.chamados.insertOne({ numero: 82, descricao: "Computador 3 travando", sala: "Lab 3", status: "aberto", nivel_prioridade: "média", data_abertura: ISODate("2026-12-21T10:10:00Z"), tecnicos: [ { matricula_tecnico: "T-099", nome: "Ninguém" } ], data_fechamneto: ISODate("2026-12-21T11:00:00Z") })
db.chamados.deleteMany({ numero: { $gt: 80 } })
db.getCollectionInfos({ name: "chamados" })[0].options.validator.$jsonSchema.required
