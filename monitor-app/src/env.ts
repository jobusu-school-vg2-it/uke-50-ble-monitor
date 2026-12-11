import { defineEnvVars } from '@sveltejs/kit/env';
import * as z from 'zod';

export const variables = defineEnvVars({
    APP_PORT: {
        schema: z
            .string()
            .default('3000')
            .transform(Number)
            .pipe(z.number().int().positive()),
    },

    APP_HOST: {
        schema: z.string().default('0.0.0.0')
    },

    DB_HOST: {
        schema: z.string().default('localhost')
    },

    DB_PORT: {
        schema: z
            .string()
            .default('3307')
            .transform(Number)
            .pipe(z.number().int().positive()),
    },

    DB_USER: {
        schema: z.string()
    },

    DB_PASSWORD: {
        schema: z.string()
    },

    DB_NAME: {
        schema: z.string().default('world_x')
    },
});