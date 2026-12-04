FROM maven:3.9-eclipse-temurin-21 AS build
WORKDIR /build
COPY pom.xml ./
COPY soporte-http/ soporte-http/
COPY src/ src/
RUN mvn -B -pl src/inspecciones -am package

FROM eclipse-temurin:21-jre-alpine
WORKDIR /app
COPY --from=build /build/src/inspecciones/target/inspecciones-1.0.0-SNAPSHOT.jar app.jar
USER 10001
ENTRYPOINT ["java", "-jar", "/app/app.jar"]
