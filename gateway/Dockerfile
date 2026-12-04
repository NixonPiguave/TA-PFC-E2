FROM node:22-alpine AS build
WORKDIR /app
COPY server.mjs token.mjs ./
RUN node --check server.mjs && node --check token.mjs
FROM node:22-alpine
WORKDIR /app
COPY --from=build /app ./
USER node
CMD ["node", "server.mjs"]
