<script lang="ts">
    import { onMount } from 'svelte';
    import {
        Chart,
        BarController,
        BarElement,
        CategoryScale,
        LinearScale,
        Tooltip,
        Legend,
        type ChartConfiguration
    } from 'chart.js';
    import { cssVar } from '#lib/utils.ts';

    Chart.register(BarController, BarElement, CategoryScale, LinearScale, Tooltip, Legend);

    let { labels, data, label = 'Dataset' }: {
        labels: string[];
        data: number[];
        label?: string;
    } = $props();

    let canvas: HTMLCanvasElement;
    let chart: Chart<'bar'> | undefined;

    onMount(() => {
        const config: ChartConfiguration<'bar'> = {
            type: 'bar',
            data: {
                labels,
                datasets: [{ label, data, backgroundColor: cssVar('--blue') }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                scales: { y: { beginAtZero: true } }
            }
        };

        chart = new Chart(canvas, config);

        return () => chart?.destroy();
    });

    $effect(() => {
        if (!chart) return;
        chart.data.labels = labels;
        chart.data.datasets[0].data = data;
        chart.update();
    });
</script>

<div class="wrapper">
    <canvas bind:this={canvas}></canvas>
</div>

<style>
    .wrapper {
        position: relative;
        height: 300px;
    }
</style>
