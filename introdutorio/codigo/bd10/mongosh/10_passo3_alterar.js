// Passo 3: inserir, alterar, apagar.
use helpdesk
db.chamados.insertMany([
  { numero: 81, descricao: "Mouse do computador 5 sem clique", sala: "Lab 3", status: "aberto", nivel_prioridade: "baixa", data_abertura: ISODate("2026-12-21T08:05:00Z"), usuario: { id_usuario: 7, nome: "Paulo Teixeira", setor: "Professores" }, tecnicos: [], equipamentos: [], andamentos: [] },
  { numero: 82, descricao: "Sem som no projetor da biblioteca", sala: "Biblioteca", status: "aberto", nivel_prioridade: "média", data_abertura: ISODate("2026-12-21T08:40:00Z"), categoria: "projetor e som", usuario: { id_usuario: 5, nome: "Marta Reis", setor: "Biblioteca" }, tecnicos: [], equipamentos: [ { patrimonio_equipamento: "PAT-0151", tipo: "projetor" } ], andamentos: [] }
])
db.chamados.countDocuments()
db.chamados.updateOne({ numero: 81 }, { status: "em atendimento" })
db.chamados.updateOne(
  { numero: 81 },
  { $set: { status: "em atendimento", categoria: "periférico" },
    $push: { tecnicos: { matricula_tecnico: "T-031", nome: "Fábio Lima", data_atendimento: ISODate("2026-12-21T00:00:00Z") },
             andamentos: { sequencia: 1, data_hora: ISODate("2026-12-21T09:00:00Z"), texto: "Mouse trocado pelo reserva; aguardando teste do professor" } } }
)
db.chamados.findOne({ numero: 81 }, { _id: 0, numero: 1, status: 1, categoria: 1, tecnicos: 1, andamentos: 1 })
db.chamados.updateOne({ numero: 73 }, { $inc: { "detalhes_tecnicos.maquinas_afetadas": 3 } })
db.chamados.findOne({ numero: 73 }, { _id: 0, numero: 1, "detalhes_tecnicos.maquinas_afetadas": 1 })
db.chamados.updateOne({ numero: 73 }, { $inc: { "detalhes_tecnicos.maquinas_afetadas": -3 } })
db.chamados.updateMany({ status: "aberto", nivel_prioridade: "alta" }, { $set: { alerta_coordenacao: true } })
db.chamados.updateMany({ alerta_coordenacao: true }, { $unset: { alerta_coordenacao: "" } })
db.chamados.updateOne({ numero: 999 }, { $set: { status: "fechado" } })
db.chamados.deleteOne({ numero: 82 })
db.chamados.find({ numero: { $gt: 80 } }, { numero: 1, _id: 0 })
db.chamados.deleteMany({ numero: { $gt: 80 } })
db.chamados.countDocuments()
db.rascunho.countDocuments()
db.rascunho.deleteMany({})
db.rascunho.countDocuments()
db.rascunho.drop()
db.Rascunho.drop()
show collections
