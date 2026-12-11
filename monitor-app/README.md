# sv

Everything you need to build a Svelte project, powered by [`sv`](https://github.com/sveltejs/cli).

## Creating a project

If you're seeing this, you've probably already done this step. Congrats!

```sh
# create a new project
npx sv create my-app
```

To recreate this project with the same configuration:

```sh
# recreate this project
pnpm dlx sv@1.8.0 create --template minimal --types ts --install pnpm monitor-app
```

## Adding features

Add features to your project with `sv add`:

```sh
pnpm dlx sv add
```

For example, to add Tailwind CSS:

```sh
pnpm dlx sv add tailwindcss
```

## Developing

Install dependencies with pnpm:

```sh
pnpm install
```

Add packages with `pnpm add <package>` (or `pnpm add -D <package>` for development dependencies). Avoid mixing package managers in this project; its lockfile is `pnpm-lock.yaml`.

Start the development server:

```sh
pnpm dev

# or start the server and open the app in a new browser tab
pnpm dev -- --open
```

## Building

To create a production version of your app:

```sh
pnpm build
```

You can preview the production build with `pnpm preview`.

> To deploy your app, you may need to install an [adapter](https://svelte.dev/docs/kit/adapters) for your target environment.
