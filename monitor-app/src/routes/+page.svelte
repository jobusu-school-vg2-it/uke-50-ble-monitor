<script lang="ts">
    import type { PageProps } from './$types';
    import LineChart from '#lib/components/LineChart.svelte';
    import { dateToString, timeToString } from '#lib/time-utils.ts';

    let { data }: PageProps = $props();

    const timeBuckets: string[] = $derived(
        data.timeBucketsRows.map((row) => timeToString(row.timeBucket))
    );
    const deviceCounts: number[] = $derived(data.timeBucketsRows.map((row) => row.deviceCount));
</script>

<h1>BLE Activity Monitor</h1>

<div class="card">
    <div class="label">
        <h2>Devices past 2 hours</h2>
    </div>
    <div class="content">
        <LineChart labels={timeBuckets} series={[{ label: 'Device Count', data: deviceCounts }]} />
    </div>
</div>

<div class="headline-stats">
    <div class="card">
        <div class="label">
            <h3 style="color: var(--text-muted)">Total unique devices</h3>
        </div>
        <div class="content">
            <h1>{data.totalUniqueDevices}</h1>
        </div>
    </div>
    <div class="card">
        <div class="label">
            <h3 style="color: var(--text-muted)">Currently visible devices</h3>
        </div>
        <div class="content">
            <h1>{deviceCounts[deviceCounts.length - 1]}</h1>
        </div>
    </div>
</div>

<style>
    h1 {
        color: var(--text);
    }

    .card {
        background-color: var(--bg-1);

        border: 2px solid var(--border-1);
        border-radius: 10px;

        display: flex;
        flex-direction: column;
        gap: 0.75rem;
        padding: 1rem 1.25rem;
    }

    .headline-stats {
        display: flex;
        gap: 1rem;

        .card {
            flex: 1;
        }
    }
</style>
