import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { getTimeBuckets, getTotalUniqueDevices } from '#lib/server/observations.service.ts';

export const load: PageServerLoad = async () => {
    try {
        const timeBucketsRows = await getTimeBuckets();
        const totalUniqueDevices = await getTotalUniqueDevices();

        return { timeBucketsRows, totalUniqueDevices };
    } catch (cause) {
        console.error('Failed to fetch time buckets from the database', cause);
        error(500, 'Could not fetch time buckets. Please try again later.');
    }
};