import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { getTimeBuckets } from '#lib/server/observations.service.ts';

export const load: PageServerLoad = async () => {
    try {
        const timeBucketsRows = await getTimeBuckets();

        return { timeBucketsRows };
    } catch (cause) {
        console.error('Failed to fetch time buckets from the database', cause);
        error(500, 'Could not fetch time buckets. Please try again later.');
    }
};