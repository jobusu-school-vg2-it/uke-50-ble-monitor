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

    Chart.register(BarController, BarElement, CategoryScale, LinearScale, Tooltip, Legend);

    interface Props {
        labels: string[];
        data: number[];
        label: string;
    }
    let { labels, data, label = 'Dataset' }: Props = $props();

    let canvas: HTMLCanvasElement;
    let chart: Chart<'bar'> | undefined;

    onMount(() => {
        const config: ChartConfiguration<'bar'> = {
            type: 'bar',
            data: {
                labels,
                datasets: [{ label, data, backgroundColor: 'var(--bg-2)' }]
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
