<?php
// Serviço de triagem em PHP. Rode: php -S localhost:8003 triagem.php
declare(strict_types=1);

function triar(bool $salaInteira, bool $impede): array
{
    if ($salaInteira) {
        return ["prioridade" => "alta", "horas" => 2];
    }
    if ($impede) {
        return ["prioridade" => "média", "horas" => 24];
    }
    return ["prioridade" => "baixa", "horas" => 120];
}

$pedido = json_decode(file_get_contents("php://input"), true);
$sala = $pedido["sala_inteira"] ?? null;
$impede = $pedido["impede"] ?? null;

header("Content-Type: application/json; charset=utf-8");
if (is_bool($sala) && is_bool($impede)) {
    $resposta = triar($sala, $impede);
} else {
    http_response_code(400);
    $resposta = ["erro" => "sala_inteira e impede são true ou false"];
}
echo json_encode($resposta, JSON_UNESCAPED_UNICODE);
