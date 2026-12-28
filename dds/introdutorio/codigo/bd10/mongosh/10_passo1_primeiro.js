// Passo 1: o primeiro documento. Cole no mongosh do Compass, uma linha por vez.
// Cada aluno usa o próprio cluster do Atlas; o banco se chama helpdesk.
use helpdesk
show dbs
db
db.rascunho.insertOne({ numero: 81, descricao: "Mouse do computador 5 sem clique", sala: "Lab 3", status: "aberto", nivel_prioridade: "baixa" })
db.rascunho.find()
show dbs
show collections
db.Rascunho.insertOne({ numero: 82, descricao: "Sem som no projetor" })
show collections
