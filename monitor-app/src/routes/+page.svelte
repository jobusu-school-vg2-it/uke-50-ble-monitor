<script lang="ts">
    import type { PageProps } from './$types';
    import BarChart from '#lib/components/BarChart.svelte';

    let { data }: PageProps = $props();

    const pad = (n: number) => n.toString().padStart(2, '0');

    function dateToString(date: Date): string {
        return `${pad(date.getDay())}.${pad(date.getMonth() + 1)}.${date.getFullYear()} ${pad(date.getHours())}:${pad(date.getMinutes())}`
    }

    const timeBuckets: string[] = $derived(data.rows.map(row => dateToString(row.timeBucket)));
    const deviceCounts: number[] = $derived(data.rows.map(row => row.deviceCount));
</script>

<h1>Devices</h1>
<BarChart labels={timeBuckets} data={deviceCounts} label='Device Count'/>
