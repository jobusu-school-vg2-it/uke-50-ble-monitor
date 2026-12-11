# Dependencies
FROM node:26-alpine AS deps

WORKDIR /app

RUN npm install --global pnpm@12.10.1

COPY package.json pnpm-lock.yaml pnpm-workspace.yaml ./
RUN pnpm install --frozen-lockfile


# Build
FROM deps AS builder

COPY . .

# SvelteKit validates dynamic env vars during route analysis; real credentials
# are provided to the running container by Compose, not the build context.
RUN DB_NAME=build_only DB_USER=build-only DB_PASSWORD=build-only pnpm run build


# Production
FROM node:22-alpine AS runner

WORKDIR /app

ENV NODE_ENV=production

RUN npm install --global pnpm@12.10.1

COPY package.json pnpm-lock.yaml pnpm-workspace.yaml ./
RUN pnpm install --prod --frozen-lockfile

COPY --from=builder /app/build ./build

EXPOSE 3000

USER node

CMD ["node", "build"]