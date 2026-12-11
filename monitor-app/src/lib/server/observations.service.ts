import { pool } from '#lib/server/db.ts';
import type { RowDataPacket } from 'mysql2';

interface TimeBucketRow extends RowDataPacket {
    time_bucket: Date;
    devices: number;
}

export async function getDevicesPerTimeBucket(bucketLimit: number = 12) {
    const sql = `
        SELECT time_of_observation AS time_bucket, COUNT(*) AS devices
        FROM observations
        GROUP BY time_of_observation
        LIMIT ?;
    `;

    const values = [bucketLimit];

    const [rows] = await pool.query<TimeBucketRow[]>(sql, values);
    return rows;
}
