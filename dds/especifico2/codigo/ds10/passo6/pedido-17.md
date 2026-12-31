# Pedido 17: ajustes

Autor: Nico (inventado). Cartão: "Quem atende escreve uma nota no chamado". Descrição do pedido: "ajustes".

O código abaixo **funciona** quando a técnica Carla o usa. Leia como quem vai cuidar dele daqui a um ano.

```diff
+++ sql/06_nota.sql
+ALTER TABLE v2.chamado ADD COLUMN nota TEXT CHECK (length(nota) <= 300);

--- src/main/java/helpdesk/Regras.java
-            case "alta" -> 2;
+            case "alta" -> 4;

--- src/main/java/helpdesk/ChamadosController.java
+    @PostMapping("/{numero}/nota")
+    public Chamado nota(@PathVariable int numero, @RequestBody String x) {
+        Chamado c = chamados.findById(numero).get();
+        c.setNota(x);
+        // c.setSituacao(Situacao.RESOLVIDO);
+        // tentei resolver junto mas deu erro, ver depois
+        return chamados.save(c);
+    }

--- src/test/java/helpdesk/PortaTest.java
-    @ParameterizedTest
-    @ValueSource(strings = {"assumir", "resolver"})
-    void soAEquipeTecnicaAtende(String acao) throws Exception {
-        api.perform(post("/api/chamados/41/" + acao).with(csrf())).andExpect(status().isForbidden());
-        verifyNoInteractions(atendimento);
-    }
```
