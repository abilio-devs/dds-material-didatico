# 1. A oficina: tem o compilador e monta o pacote.
FROM eclipse-temurin:25-jdk AS oficina
WORKDIR /obra
RUN apt-get update && apt-get install -y curl
COPY . .
RUN bash baixar.sh && bash empacotar.sh 1.1.0

# 2. A casa: só o que precisa para rodar. Sem compilador e sem código-fonte.
FROM eclipse-temurin:25-jre
WORKDIR /app
RUN useradd --system helpdesk
COPY --from=oficina /obra/dist/helpdesk-1.1.0 .
USER helpdesk
ENV ENDERECO=0.0.0.0 REGISTRO=tela
CMD ["java", "-XX:MaxRAMPercentage=60", "-Dstdout.encoding=UTF-8", "-jar", "helpdesk.jar"]
