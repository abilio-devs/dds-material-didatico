-- A foto da casa nova, com os mesmos campos da velha. Copie para nova.json, fora do Git.
SELECT jsonb_build_object('tirada_em', now(), 'chamados', (
    SELECT jsonb_agg(jsonb_build_object(
        'numero', c.numero, 'sala', c.sala, 'problema', c.problema, 'prioridade', c.prioridade,
        'aberto_em', c.aberto_em, 'situacao', c.situacao, 'tecnico', d.matricula) ORDER BY c.numero)
    FROM nova.chamado c
    LEFT JOIN nova.conta k ON k.id = c.atendido_por
    LEFT JOIN chegada.de_para d ON d.usuario = k.usuario)) AS foto;
