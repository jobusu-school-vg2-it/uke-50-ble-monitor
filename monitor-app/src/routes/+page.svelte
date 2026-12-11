<script lang="ts">
    import type { PageProps } from './$types';
    import BarChart from '#lib/components/BarChart.svelte';

    let { data }: PageProps = $props();

    const timeBuckets: string[] = $derived(data.rows.map(row => row.timeBucket.toString()));
    const deviceCounts: number[] = $derived(data.rows.map(row => row.deviceCount));
</script>

<h1>Devices</h1>
<BarChart labels={timeBuckets} data={deviceCounts} label='Device Count'/>
