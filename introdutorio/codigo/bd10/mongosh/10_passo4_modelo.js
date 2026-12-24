// Passo 4: embutir ou referenciar.
use helpdesk
db.chamados.findOne({ numero: 63 }, { _id: 0, numero: 1, usuario: 1, tecnicos: 1, andamentos: 1 })
db.tecnicos.findOne({ matricula: "T-027" })
db.chamados.countDocuments({ "tecnicos.nome": "Diego Ramos" })
db.chamados.countDocuments({ "usuario.id_usuario": 1 })
db.chamados.find({ "tecnicos.matricula_tecnico": "T-023", status: { $ne: "fechado" } }, { numero: 1, descricao: 1, _id: 0 }).sort({ numero: 1 })
