import { pool } from '#lib/server/db.ts';
import type { RowDataPacket } from 'mysql2';

interface TimeBucketRow extends RowDataPacket {
    timeBucket: Date;
    deviceCount: number;
}

interface UniqueDeviceCountRow extends RowDataPacket {
    uniqueDeviceCount: number;
}

export async function getTimeBuckets(bucketLimit: number = 12): Promise<TimeBucketRow[]> {
    const sql = `
        SELECT timeBucket, deviceCount
        FROM (
            SELECT time_of_observation AS timeBucket, COUNT(*) AS deviceCount
            FROM observations
            GROUP BY time_of_observation
            ORDER BY time_of_observation DESC
            LIMIT ?
        ) AS recent_buckets
        ORDER BY timeBucket ASC;
    `;

    const values = [bucketLimit];

    const [rows] = await pool.query<TimeBucketRow[]>(sql, values);
    return rows;
}

export async function getTotalUniqueDevices(): Promise<number> {
    const sql = `
        SELECT COUNT(DISTINCT address) AS uniqueDeviceCount
        FROM observations;
    `;

    const [rows] = await pool.query<UniqueDeviceCountRow[]>(sql);
    return rows[0].uniqueDeviceCount;
}
