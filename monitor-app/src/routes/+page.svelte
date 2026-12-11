<script lang="ts">
    import type { PageProps } from './$types';
    import LineChart from '#lib/components/LineChart.svelte';
    import { dateToString, timeToString } from '#lib/time-utils.ts';

    let { data }: PageProps = $props();

    const timeBuckets: string[] = $derived(data.timeBucketsRows.map((row) => timeToString(row.timeBucket)));
    const deviceCounts: number[] = $derived(data.timeBucketsRows.map((row) => row.deviceCount));

    console.log(data.timeBucketsRows[data.timeBucketsRows.length - 1])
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

        </div>
        <div class="content">
            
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
        gap: 1.25rem;
        padding: 1rem 1.25rem;
    }
</style>
