FROM maven:3.9-eclipse-temurin-21 AS build
WORKDIR /build
COPY pom.xml ./
COPY soporte-http/ soporte-http/
COPY src/ src/
RUN cp src/turnos-pagos/db/demo.sql src/turnos-pagos/src/main/resources/demo.sql
RUN mvn -B -pl src/turnos-pagos -am package

FROM eclipse-temurin:21-jre-alpine
WORKDIR /app
COPY --from=build /build/src/turnos-pagos/target/turnos-pagos-1.0.0-SNAPSHOT.jar app.jar
USER 10001
ENTRYPOINT ["java", "-jar", "/app/app.jar"]
