# 1. Uma oficina monta a tela.
FROM node:22-slim AS tela
WORKDIR /tela
COPY tela/package.json tela/package-lock.json ./
RUN npm ci
COPY tela/ ./
RUN npm run build

# 2. Outra monta a API, com a tela dentro.
FROM eclipse-temurin:25-jdk AS api
WORKDIR /api
COPY api/ ./
COPY --from=tela /tela/dist src/main/resources/static
RUN sh mvnw -q package -DskipTests

# 3. A casa: só o que precisa para rodar, com um usuário sem poderes.
FROM eclipse-temurin:25-jre
WORKDIR /app
RUN useradd --system helpdesk
COPY --from=api /api/target/helpdesk-api-*.jar helpdesk.jar
USER helpdesk
ENV SPRING_PROFILES_ACTIVE=nuvem TZ=America/Sao_Paulo
CMD ["java", "-XX:MaxRAMPercentage=60", "-XX:TieredStopAtLevel=1", "-jar", "helpdesk.jar"]
