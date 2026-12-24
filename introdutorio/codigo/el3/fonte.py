# fonte.py: o caminho da energia, da tomada ao ESP32 (capítulo EL3)
# Valores de exemplo: um carregador antigo, de transformador.

tensao_rede = 127  # V eficaz da tomada (só o professor mede)
tensao_trafo = 9  # V eficaz na saída do transformador
queda_diodo = 0.7  # V em cada diodo de silício que conduz
frequencia = 60  # Hz da rede no Brasil
capacitor = 0.0022  # F (2200 µF)
corrente = 0.25  # A que o circuito puxa

print("=== 1. Transformador ===")
pico_rede = tensao_rede * 2 ** 0.5
relacao = tensao_rede / tensao_trafo
pico_trafo = tensao_trafo * 2 ** 0.5
print("Pico da tomada:", round(pico_rede, 1), "V")
print("Relação de espiras:", round(relacao, 1), "para 1")
print("Pico na saída do transformador:", round(pico_trafo, 2), "V")

print("=== 2. Ponte retificadora ===")
pico_retificado = pico_trafo - 2 * queda_diodo
print("Pico depois da ponte:", round(pico_retificado, 2), "V")

print("=== 3. Capacitor de filtro ===")
ondulacao = corrente / (2 * frequencia * capacitor)
minimo = pico_retificado - ondulacao
print("Ondulação:", round(ondulacao, 2), "V")
print("A tensão fica entre", round(minimo, 2), "e", round(pico_retificado, 2), "V")

print("=== 4. Regulador de 3,3 V do ESP32 (entrada: 5 V do USB) ===")
entrada = 5.0
saida = 3.3
corrente_placa = 0.25  # A, com o Wi-Fi ligado (estimativa de pico)
perdida = (entrada - saida) * corrente_placa
eficiencia = saida / entrada * 100
print("Potência virando calor no regulador:", round(perdida, 3), "W")
print("Eficiência:", round(eficiencia), "%")
