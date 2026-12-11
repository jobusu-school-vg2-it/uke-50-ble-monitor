import { pool } from '#lib/server/db.ts';
import type { RowDataPacket } from 'mysql2';

interface TimeBucketRow extends RowDataPacket {
    timeBucket: Date;
    deviceCount: number;
}

export async function getTimeBuckets(bucketLimit: number = 12): Promise<TimeBucketRow[]> {
    const sql = `
        SELECT time_of_observation AS timeBucket, COUNT(*) AS deviceCount
        FROM observations
        GROUP BY time_of_observation
        LIMIT ?;
    `;

    const values = [bucketLimit];

    const [rows] = await pool.query<TimeBucketRow[]>(sql, values);
    return rows;
}
