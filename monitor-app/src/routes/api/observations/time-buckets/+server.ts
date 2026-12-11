import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { getTimeBuckets } from '#lib/server/observations.service.ts';

export const GET: RequestHandler = async () => {
    try {
        const timeBuckets = await getTimeBuckets();
        return Response.json(timeBuckets);
    } catch (cause) {
        console.error('Failed to fetch time buckets', cause);
        error(500, 'Unknown API error');
    }
};
